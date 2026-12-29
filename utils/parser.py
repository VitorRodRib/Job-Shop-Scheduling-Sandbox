import io

def parse_jssp_input(input_string):
    data = io.StringIO(input_string.strip())

    # Lendo a first line com k e m
    try:
        first_line = data.readline().strip()
        k, m = map(int, first_line.split())
    except Exception as e:
        print(f"Erro ao ler k (jobs) e m (máquinas) na first line: {e}")
        return None

    # Lendo as operações para cada Job
    operations = []

    for i in range(k):
        line = data.readline().strip()
        if not line:
            print(f"Aviso: linha de dados faltando para o trabalho {i}.")
            break

        values = list(map(int, line.split()))
        job_operations = []

        # Agrupar em pares (máquina, time)
        for j in range(0, len(values), 2):
            machine = values[j]
            time = values[j+1]

            job_operations.append((machine, time))

        operations.append(job_operations)

    if len(operations) != k:
         print(f"Erro: Esperado {k} trabalhos, mas foram lidos apenas {len(operations)}.")
         return None

    problem = {
        'num_jobs': k,
        'num_machines': m,
        'operations': operations
    }

    print(f"Leitura concluída: {k} trabalhos, {m} máquinas.")
    return problem