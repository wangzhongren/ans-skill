"""Project-wide agent bindings and FIFO reservations derived from verified task journals.

The host owns actual processes. An ID names a host context, never a credential.
Call under the project team lock. Only the caller's task journal is ever written.
"""
from dataclasses import dataclass, field

from coordination_store import now
from personnel import task_records
from team import file_key, identity, leaders, require


COMMANDS = ('agent-status', 'cancel-queue', 'expire-agent')


def location(task, node):
    return dict(taskId=task, nodeId=node['nodeId'], roleId=node['roleId'])


def same_node(item, task, node):
    return item['taskId'] == task and item['nodeId'] == node['nodeId']


@dataclass
class AgentIndex:
    """A single role's view plus the project-wide worker and write reservations."""
    role_id: str
    order: int = 0
    worker_id: str | None = None
    active: dict | None = None
    previous: tuple | None = None
    target: tuple | None = None
    queue: list = field(default_factory=list)
    expired: dict = field(default_factory=dict)
    owners: dict = field(default_factory=dict)
    writes: list = field(default_factory=list)

    @property
    def action(self):
        if self.worker_id:
            return 'reuse'
        return 'restore' if self.previous else 'create'

    def waiting(self, task, node):
        return self.active is not None or bool(self.queue and not same_node(self.queue[0], task, node))

    def next_queued(self):
        return self.queue[0] if self.queue else None

    def check_capacity(self, config, node):
        capacity = config.get('maxConcurrentWorkers', 4)
        require(type(capacity) is int and capacity > 0, 'Invalid worker capacity')
        require(len(self.writes) < capacity, 'Worker capacity exhausted')
        writes = set(map(file_key, node['writeSet']))
        require(not any(writes & other for other in self.writes), 'Concurrent write conflict')

    def resolve(self, request, config):
        candidate = request.get('workerId')
        if 'workerId' in request:
            require(isinstance(candidate, str) and candidate and candidate.strip() == candidate
                    and candidate.isprintable(), 'Invalid workerId')
        worker = self.worker_id or candidate
        if worker:
            key = worker.casefold()
            require(key not in leaders(config), 'Leader cannot be assigned as a worker')
            require(worker != request['schedulerToken'], 'Worker identity cannot be a credential')
            require(key not in self.expired, 'Expired workerId cannot be reused')
            require(self.owners.get(key, self.role_id) == self.role_id, 'Worker is bound to another role')
            require(self.worker_id or key not in self.owners, 'Restoration needs a new workerId')
        return worker


def project_agents(root, role_id, task_id=None, node_id=None, *, records=None):
    """Read only validated event pages. Legacy active assignments still reserve their roles."""
    index = AgentIndex(role_id)
    assignments = []
    waiting = []
    legacy = {}
    for record in task_records(root, verified_only=True) if records is None else records:
        plan, state = record['plan'], record['state']
        task = plan['taskId']
        for entry in state.get('expiredAgents', []):
            index.expired[entry['workerId'].casefold()] = entry
        nodes = {node['nodeId']: node for node in plan['nodes']}
        for current in state['nodes']:
            node = nodes[current['nodeId']]
            rid = node['roleId']
            require(current.get('roleId', rid) == rid, 'Assignment role mismatch')
            worker = current.get('workerId')
            binding = current.get('agentBinding', {})
            ticket = current.get('agentQueue')
            index.order = max(index.order, binding.get('order', 0), ticket['order'] if ticket else 0)
            if current.get('active'):
                require(worker and not ticket, 'Active assignment has no unique agent')
                index.writes.append(set(map(file_key, node['writeSet'])))
            if worker and (binding or current.get('active')):
                owner = index.owners.setdefault(worker.casefold(), rid)
                require(owner == rid, 'Worker is bound to multiple roles')
            elif worker and state.get('schemaVersion') == 2:
                legacy.setdefault(worker.casefold(), set()).add(rid)
            require(rid.casefold() != role_id.casefold() or rid == role_id, 'Conflicting role IDs')
            if rid != role_id:
                continue
            if ticket and ticket['planRevision'] == plan['planRevision']:
                waiting.append((ticket['order'], task, node['nodeId'],
                                dict(location(task, node), planRevision=ticket['planRevision'])))
            if current.get('active'):
                require(index.active is None, 'Multiple active tasks for this role')
                index.active = dict(location(task, node), attemptId=current['attemptId'],
                                    workerId=worker, status=current['status'])
            if worker and (binding or current.get('active') or state.get('schemaVersion') == 2):
                assignments.append((task, node, current))
                if task == task_id and node['nodeId'] == node_id:
                    index.target = (task, node, current)
    for position, (_, _, _, item) in enumerate(sorted(waiting), 1):
        index.queue.append(dict(item, position=position))
    # An old idle ID used by multiple roles has no unambiguous owner. Require a
    # new host ID for restoration instead of assigning it to whichever task runs first.
    for worker, roles in legacy.items():
        index.owners.setdefault(worker, next(iter(roles)) if len(roles) == 1 else None)
    if assignments:
        # Task timestamps change for unrelated events. Only an active assignment
        # or a persisted binding serial can disambiguate old host IDs.
        def priority(item):
            task, node, current = item
            return (bool(current.get('active')), current.get('agentBinding', {}).get('order', 0),
                    current['workerId'].casefold() in index.expired, task, node['nodeId'])

        index.previous = max(assignments, key=priority)
        latest = index.previous[2]['workerId']
        current_workers = {s['workerId'] for _, _, s in assignments
                           if (s.get('active') or s.get('agentBinding')) and s['workerId'].casefold() not in index.expired}
        require(len(current_workers) <= 1, 'Conflicting agent bindings for this role')
        unambiguous = current_workers or len({s['workerId'] for _, _, s in assignments}) == 1
        if unambiguous and latest.casefold() not in index.expired and index.owners.get(latest.casefold()) == role_id:
            index.worker_id = latest
        require(not index.active or index.worker_id, 'Expired worker is still active')
    return index


def record_binding(index, state, node, role, plan_revision, action):
    state['agentBinding'] = dict(order=index.order+1, agentAction=action, card=role['card'],
                                 boundary=role['boundary'], planRevision=plan_revision,
                                 revisions=state.get('assignedRevisions', node['revisions']))


def release_hint(root, node, state, role, plan_revision):
    """A broken or conflicting foreign record cannot prevent a genuine stop or pass."""
    try:
        index = project_agents(root, node['roleId'])
        if not state.get('agentBinding') and index.active:
            # Preserve a confirmed legacy host before it goes idle. A conflict
            # raises above, allowing release but leaving the identity unresolved.
            record_binding(index, state, node, role, plan_revision, 'reuse')
        return {'nextQueued': index.next_queued()}
    except (ValueError, OSError, KeyError, TypeError):
        return {'nextQueued': None, 'agentWarning': 'Reconcile project agent records before dispatch'}


def handoff(index, role):
    """Allow-list context. Never copy assignment credentials, environment or raw check commands."""
    if not index.previous:
        return None
    # A retry may have waited behind another task. Carry the target's last attempt
    # rather than the intervening task's report, while retaining host expiry context.
    task, node, state = index.target or index.previous
    binding = state.get('agentBinding', {})
    latest_worker = index.previous[2]['workerId']
    expired = index.expired.get(latest_worker.casefold()) or index.expired.get(state['workerId'].casefold(), {})
    report = state.get('latestReport')
    attempt = state['attemptId']
    verdict = state.get('acceptance') or next((v for v in reversed(state.get('acceptanceHistory', []))
                                               if v.get('attemptId') == attempt), None)
    evidence = state.get('checkEvidence', {}).values() or [
        check for check in state.get('checkHistory', []) if check.get('producer', {}).get('attemptId') == attempt]
    return dict(location(task, node), **identity(node), workerId=state['workerId'],
                attemptId=state['attemptId'], status=state['status'],
                card=binding.get('card', role.get('card')), boundary=binding.get('boundary', role.get('boundary')),
                writeSet=node['writeSet'], readSet=node.get('readSet', []), checks=node.get('checks', []),
                revisions=binding.get('revisions', state.get('assignedRevisions')),
                planRevision=binding.get('planRevision'), reason=state.get('reason'),
                expiryReason=expired.get('reason'), expiredWorkerId=expired.get('workerId'),
                latestReport={k: report[k] for k in ('reportId', 'kind', 'summary') if k in report} if report else None,
                acceptance={k: verdict[k] for k in ('verdict', 'summary') if k in verdict} if verdict else None,
                evidence=[dict({k: entry[k] for k in ('checkId', 'path', 'sha256', 'exitCode') if k in entry},
                               attemptId=entry.get('producer', {}).get('attemptId', state['attemptId']))
                          for entry in evidence])


def agent_status(index, task, node, role):
    return dict(location(task, node), status='ok', workerId=index.worker_id, agentAction=index.action,
                active=index.active, queue=index.queue, handoff=handoff(index, role))


def queue_dispatch(index, store, bundle, node, state):
    """Idempotently enqueue only the node, never an assignment or a consent receipt."""
    item = next((q for q in index.queue if same_node(q, store.task, node)), None)
    if item is None:
        revision = bundle['plan']['planRevision']
        state['agentQueue'] = dict(order=index.order+1, planRevision=revision, previousStatus=state['status'])
        state['status'] = 'queued'
        store.commit(bundle, 'agent-queued', 'Waiting for the role agent', node['nodeId'])
        item = dict(location(store.task, node), planRevision=revision, position=len(index.queue)+1)
    return dict(item, status='queued', workerId=index.worker_id)


def clear_queue(state):
    ticket = state.pop('agentQueue', None)
    if ticket:
        state['status'] = ticket['previousStatus']


def cancel_queue(index, store, bundle, node, state):
    require(state.get('agentQueue') and not state['active'], 'Node is not queued')
    clear_queue(state)
    result = store.commit(bundle, 'agent-queue-cancelled', 'Removed waiting node', node['nodeId'])
    next_item = next((q for q in index.queue if not same_node(q, store.task, node)), None)
    return dict(result, **location(store.task, node), nextQueued=dict(next_item, position=1) if next_item else None)


def expire_agent(index, store, bundle, node, state, role, request):
    """Only the controller of an active assignment may retire its confirmed-stopped host."""
    require(index.worker_id and request.get('workerId') == index.worker_id, 'Expected the bound workerId')
    reason = request.get('reason')
    require(isinstance(reason, str) and reason.strip() and request.get('confirmedStopped') is True,
            'Reason and confirmedStopped=true required')
    context = handoff(index, role)
    context['expiryReason'] = reason
    context['expiredWorkerId'] = index.worker_id
    next_item = index.next_queued()
    if index.active:
        require(same_node(index.active, store.task, node) and state.get('active')
                and request.get('attemptId') == state['attemptId'], 'Active agent requires its task, node and attemptId')
        state.pop('assignmentCredentialHash', None)
        revision = bundle['plan']['planRevision']
        # An interrupted assignment retains priority over later requests.
        retry = not state.get('pauseRequested') and state['status'] in {'failed', 'blocked'}
        prior = state['status'] if retry else 'pending'
        state.update(active=False, pauseRequested=False, acknowledgedRevisions=None, status='queued',
                     agentQueue=dict(order=0, planRevision=revision, previousStatus=prior))
        next_item = dict(location(store.task, node), position=1, planRevision=revision)
    bundle['state'].setdefault('expiredAgents', []).append(
        dict(roleId=node['roleId'], workerId=index.worker_id, reason=reason, expiredAt=now()))
    result = store.commit(bundle, 'agent-expired', 'Host agent confirmed stopped: '+reason, node['nodeId'])
    return dict(result, **location(store.task, node), agentAction='restore', nextQueued=next_item, handoff=context)
