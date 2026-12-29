import collections

# ================================================================
# Busca Tabu
# ================================================================
class TabuSearch:
    def __init__(self, initial_jssp, tenure, max_iterations):
        self.current_jssp = initial_jssp
        self.best_jssp = initial_jssp
        self.tenure = tenure
        self.max_iterations = max_iterations
        self.tabu_list = collections.deque(maxlen=tenure)

    def run(self):
        best_makespan = self.best_jssp.calc_makespan()
        print(f"\nIniciando Busca Tabu | Makespan Inicial: {best_makespan}\n")

        for it in range(self.max_iterations):
            neighbors = self.current_jssp.get_critical_neighbors()
            neighbors.sort(key=lambda n: n[0].calc_makespan())

            best_neighbor = None
            best_move = None

            for neighbor, move in neighbors:
                mspan = neighbor.calc_makespan()
                if move not in self.tabu_list or mspan < best_makespan:
                    best_neighbor = neighbor
                    best_move = move
                    break

            if best_neighbor is None:
                break

            self.current_jssp = best_neighbor
            self.tabu_list.append(best_move)

            cur_fit = best_neighbor.calc_makespan()
            if cur_fit < best_makespan:
                self.best_jssp = best_neighbor
                best_makespan = cur_fit

            print(f"Iteration {it+1}: Best = {best_makespan}")

        return self.best_jssp