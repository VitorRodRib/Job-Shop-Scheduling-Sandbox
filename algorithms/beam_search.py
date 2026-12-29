# ================================================================
# Busca em Feixe
# ================================================================
class BeamSearch:
    def __init__(self, initial_jssp, beam_width, max_iterations):
        self.initial_jssp = initial_jssp
        self.beam_width = beam_width
        self.max_iterations = max_iterations
        self.best_jssp = initial_jssp

    def run(self):
        beam = [self.initial_jssp]
        best_makespan = self.initial_jssp.calc_makespan()

        print(f"\nIniciando Busca em Feixe | Makespan Inicial: {best_makespan}\n")

        for it in range(self.max_iterations):
            candidates = []

            for jssp in beam:
                neighbors = jssp.get_critical_neighbors()
                for neighbor, move in neighbors:
                    candidates.append(neighbor)

            if not candidates:
                break

            # remove duplicatas (pela solução)
            unique = {}
            for c in candidates:
                key = tuple(c.solution)
                if key not in unique:
                    unique[key] = c

            candidates = list(unique.values())

            # ordena por makespan
            candidates.sort(key=lambda x: x.calc_makespan())

            # seleciona os melhores do feixe
            beam = candidates[:self.beam_width]

            current_best = beam[0]
            current_best_fit = current_best.calc_makespan()

            if current_best_fit < best_makespan:
                self.best_jssp = current_best
                best_makespan = current_best_fit

            #print(f"Iteration {it+1}: Best = {best_makespan}")

        return self.best_jssp