import numpy as np
from job_shop_scheduling import JobShopScheduling

# ================================================================
# Colônia de formigas 3D
# ================================================================
class AntColonyOptimization:
    def __init__(self, initial_jssp, colony_size, max_iterations, alpha, beta, rho, Q):
        self.initial_jssp = initial_jssp
        self.best_jssp = initial_jssp
        self.colony_size = colony_size
        self.max_iterations = max_iterations
        self.alpha = alpha
        self.beta = beta
        self.rho = rho
        self.Q = Q

        # 3D Matrix: [Machine][Job][Step]
        self.pheromones = np.full((initial_jssp.m, initial_jssp.k, initial_jssp.m), 0.5)

        # Pre-calculate Work Remaining for the Heuristic (MWKR)
        self.work_remaining = []
        for job_ops in initial_jssp.operations:
            job_total = sum(op[1] for op in job_ops)
            remaining = [job_total]
            current = job_total
            for i in range(len(job_ops) - 1):
                current -= job_ops[i][1]
                remaining.append(current)
            self.work_remaining.append(remaining)

    def generate_ant_solution(self):
        sol = []
        job_steps = [0] * self.best_jssp.k
        total_ops = self.best_jssp.k * self.best_jssp.m

        while len(sol) < total_ops:
            candidates = [j for j in range(self.best_jssp.k) if job_steps[j] < self.best_jssp.m]
            if not candidates: break

            probs = self.calc_probs(candidates, job_steps)
            next_job = np.random.choice(candidates, p=probs)
            sol.append(next_job)
            job_steps[next_job] += 1
        return sol

    def calc_probs(self, candidates, job_steps):
        potentials = []
        for c_id in candidates:
            step = job_steps[c_id]
            machine_id, _ = self.initial_jssp.operations[c_id][step]

            # Heuristic: Most Work Remaining (MWKR)
            # Higher weight to jobs that have a long way to go
            h_val = self.work_remaining[c_id][step]

            p_val = self.pheromones[machine_id, c_id, step]
            potentials.append((p_val ** self.alpha) * (h_val ** self.beta))

        sum_p = sum(potentials)
        return [p / sum_p for p in potentials] if sum_p > 0 else [1/len(candidates)]*len(candidates)

    def update_pheromones(self, ranked_solutions):
        # 1. Evaporation
        self.pheromones *= (1 - self.rho)

        # 2. Rank-Based Update (Top 5)
        w = min(5, len(ranked_solutions))
        for rank in range(w):
            sol_seq, m_span = ranked_solutions[rank]
            weight = w - rank
            deposit = (self.Q / m_span) * weight
            self._apply_deposit(sol_seq, deposit)

        # 3. Global Best Reinforcement
        best_deposit = (self.Q / self.best_jssp.calc_makespan()) * (w + 1)
        self._apply_deposit(self.best_jssp.solution, best_deposit)

        # 4. Limit Pheromones (MMAS) to prevent stagnation
        np.clip(self.pheromones, 0.01, 5.0, out=self.pheromones)

    def _apply_deposit(self, sol_seq, amount):
        counters = [0] * self.initial_jssp.k
        for j_id in sol_seq:
            step = counters[j_id]
            m_id = self.initial_jssp.operations[j_id][step][0]
            self.pheromones[m_id, j_id, step] += amount
            counters[j_id] += 1

    def run(self):
        best_makespan = self.best_jssp.calc_makespan()

        for it in range(self.max_iterations):
            ants = []
            for _ in range(self.colony_size):
                seq = self.generate_ant_solution()
                ant_obj = JobShopScheduling(self.initial_jssp.k, self.initial_jssp.m,
                                          self.initial_jssp.operations, seq)
                ants.append((ant_obj, ant_obj.calc_makespan()))

            # Sort and Local Search on Top 20%
            ants.sort(key=lambda x: x[1])
            elite_count = max(1, self.colony_size // 5)
            iteration_refined = []

            for i in range(elite_count):
                current_ant, _ = ants[i]
                neighbors = current_ant.get_critical_neighbors()

                if neighbors:
                    # Find best among neighbors
                    best_n = min(neighbors, key=lambda x: x[0].calc_makespan())[0]
                    m_span = best_n.calc_makespan()
                    iteration_refined.append((best_n.solution, m_span))

                    if m_span < best_makespan:
                        best_makespan = m_span
                        self.best_jssp = best_n
                else:
                    iteration_refined.append((current_ant.solution, ants[i][1]))

            # Update with ranked local-searched ants
            iteration_refined.sort(key=lambda x: x[1])
            self.update_pheromones(iteration_refined)

            if (it + 1) % 100 == 0:
                print(f"Iteration {it+1}: Best = {best_makespan}")

        return self.best_jssp