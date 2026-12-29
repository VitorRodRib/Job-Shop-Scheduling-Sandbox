import numpy as np

from job_shop_scheduling import JobShopScheduling

from algorithms import TabuSearch
from algorithms import BeamSearch
from algorithms import AntColonyOptimization

from utils import parse_jssp_input
from utils import create_gantt_diagram

if __name__ == "__main__":
    INPUT_DATA = """
 10 10
 0 29 1  9 2 49 3 62 4 44 5 14 6 45 7 91 8 69 9  5
 0 43 2 75 4 69 3 46 1 72 5 30 6 46 7 87 8 44 9 93
 1 91 0 39 3 90 2 10 4 39 5 40 6 77 7 32 8 48 9 36
 1 81 2 71 4 94 6 63 0 80 5  9 3 97 8 42 7 56 9 49
 2 14 1 22 0 60 4 75 5 46 8 69 3 21 6 86 7 72 9 63
 1 84 2 46 0 40 3 53 4 16 5 26 6 81 7 79 8 71 9 99
 1 46 0 37 3 61 2 13 6 32 5 21 4 32 8 89 7 30 9 55
 2 31 0 86 1 46 5 74 3 32 6 88 8 19 9 48 7 36 4 79
 0 76 1 69 3 76 5 51 2 85 9 11 6 40 7 89 4 26 8 74
 1 85 0 13 2 61 6  7 8 64 9 76 5 47 3 52 4 47 7  7"""

    problem_jss = parse_jssp_input(INPUT_DATA)

    if problem_jss:
        k = problem_jss['num_jobs']
        m = problem_jss['num_machines']
        operations = problem_jss['operations']

        max_iterations = 1000

        # Tabu Search
        tenure = 10

        # Beam Search
        beam_width = 20

        # Ant Colony Optimization
        colony_size = 20
        alpha = 0.2
        beta = 0.8
        rho = 0.7
        Q = 50

        makespans = []
        best_solution = None
        best_global_solution = None
        best_global_makespan = float('inf')

        algorithm_choice = int(input('TabuSearch(1) | BeamSearch(2) | ACO(3): '))

        for i in range(10):
            initial_jssp = JobShopScheduling(k, m, operations, None, None)

            if algorithm_choice == 1:
                print('\n' + '-' * 20 + f' {i+1}º RUN | TABU SEARCH ' + '-' * 20)
                ts = TabuSearch(initial_jssp, tenure, max_iterations)
                best_solution = ts.run()
            elif algorithm_choice == 2:
                print('\n' + '-' * 20 + f' {i+1}º RUN | BEAM SEARCH ' + '-' * 20)
                bs = BeamSearch(initial_jssp, beam_width, max_iterations)
                best_solution = bs.run()
            elif algorithm_choice == 3:
                print('\n' + '-' * 20 + f' {i+1}º RUN | ANT COLONY OPTIMIZATION ' + '-' * 20)
                aco = AntColonyOptimization(initial_jssp, colony_size, max_iterations, alpha, beta, rho, Q)
                best_solution = aco.run()

            makespan = best_solution.calc_makespan()
            makespans.append(makespan)

            # Atualiza a melhor solução global
            if makespan < best_global_makespan:

                best_global_makespan = makespan
                best_global_solution = best_solution

                print("-> Nova melhor solução global encontrada!")

            print(f'\n-> Melhor Solução (Makespan = {makespan}):')

        print(f'Best Makespan: {best_global_makespan}')
        print(f'Mean: {np.mean(makespans)}')
        print(f'SIZE: {k} x {m}')
        print(f'Solution: {best_global_solution.solution}')
        print('-' * 100)
        for i, makespan in enumerate(makespans):
            print(f'Run {(i+1):2} (Makespan): {makespan}')

        create_gantt_diagram(best_global_solution)