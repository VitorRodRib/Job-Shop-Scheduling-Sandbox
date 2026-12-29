import random
import collections

class JobShopScheduling:
    def __init__(self, k, m, operations, solution=None, seed=None):
        self.k = k
        self.m = m
        self.operations = operations

        if solution is None:
            self.solution = self._bidir(seed)
        else:
            self.solution = solution

    # ============================================================
    # BiDiR – geração de solução inicial garantidamente válida
    # ============================================================
    def _bidir(self, seed=None):
        if seed is not None:
            random.seed(seed)

        total_ops = self.m

        U = {(j, o) for j in range(self.k) for o in range(total_ops)}
        F = {(j, 0) for j in range(self.k)}
        B = {(j, total_ops - 1) for j in range(self.k)}

        S = collections.deque()
        scheduled = set()

        while U:
            direction = random.choice(["F", "B"])
            if direction == "F" and not F:
                direction = "B"
            if direction == "B" and not B:
                direction = "F"

            if direction == "F":
                op = random.choice(list(F))
                S.append(op)
            else:
                op = random.choice(list(B))
                S.appendleft(op)

            j, o = op

            F.discard(op)
            B.discard(op)
            U.remove(op)
            scheduled.add(op)

            if o + 1 < total_ops:
                succ = (j, o + 1)
                if succ in U:
                    F.add(succ)

            if o - 1 >= 0:
                pred = (j, o - 1)
                if pred in U:
                    B.add(pred)

        return [job_id for job_id, _ in S]

    # ============================================================
    # Cálculo do Makespan
    # ============================================================
    def calc_makespan(self):
        machine_time = [0] * self.m
        job_time = [0] * self.k
        job_step = [0] * self.k

        for job_id in self.solution:
            idx_op = job_step[job_id]
            if idx_op >= self.m:
                raise ValueError("Solução inválida")

            machine, duration = self.operations[job_id][idx_op]
            start = max(machine_time[machine], job_time[job_id])
            end = start + duration

            machine_time[machine] = end
            job_time[job_id] = end
            job_step[job_id] += 1

        return max(machine_time)

    # ============================================================
    # Caminho crítico + blocos críticos + swap adjacente
    # ============================================================
    def get_critical_neighbors(self):
        machine_time = [0] * self.m
        job_time = [0] * self.k
        job_step = [0] * self.k

        timeline = []

        for idx, job_id in enumerate(self.solution):
            op_idx = job_step[job_id]
            machine, duration = self.operations[job_id][op_idx]

            start = max(machine_time[machine], job_time[job_id])
            end = start + duration

            timeline.append({
                'start': start,
                'end': end,
                'machine': machine,
                'job': job_id,
                'op': op_idx,
                'sol_idx': idx
            })

            machine_time[machine] = end
            job_time[job_id] = end
            job_step[job_id] += 1

        current = max(timeline, key=lambda x: x['end'])
        critical_path = [current]

        while current['start'] > 0:
            preds = []
            for op in timeline:
                if op['end'] == current['start']:
                    if op['job'] == current['job'] and op['op'] == current['op'] - 1:
                        preds.append(op)
                    if op['machine'] == current['machine']:
                        preds.append(op)
            if not preds:
                break
            current = max(preds, key=lambda x: x['end'])
            critical_path.append(current)

        critical_path.reverse()

        blocks = []
        current_block = [critical_path[0]]

        for i in range(1, len(critical_path)):
            if critical_path[i]['machine'] == critical_path[i - 1]['machine']:
                current_block.append(critical_path[i])
            else:
                if len(current_block) > 1:
                    blocks.append(current_block)
                current_block = [critical_path[i]]

        if len(current_block) > 1:
            blocks.append(current_block)

        neighbors = []

        for block in blocks:
            for i in range(len(block) - 1):
                a = block[i]['sol_idx']
                b = block[i + 1]['sol_idx']

                new_sol = list(self.solution)
                new_sol[a], new_sol[b] = new_sol[b], new_sol[a]

                neighbor = JobShopScheduling(
                    self.k,
                    self.m,
                    self.operations,
                    new_sol
                )

                neighbors.append((neighbor, (a, b)))

        return neighbors