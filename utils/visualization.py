import pandas as pd
import matplotlib.pyplot as plt

def create_gantt_diagram(problem):
    if not problem:
        print("Não é possível gerar o Gantt: problem de dados ausente.")
        return

    k = problem.k
    m = problem.m
    operations = problem.operations
    solution = problem.solution

    machine_time = [0] * m
    job_time = [0] * k
    job_step = [0] * k

    gantt_data = []

    if len(solution) != k * m:
        print(f"Erro: O tamanho da solução ({len(solution)}) deve ser k*m ({k*m}).")
        return

    for job_id in solution:

        if job_step[job_id] >= m:
            continue

        operation_idx = job_step[job_id]
        machine_idx, duration_time = operations[job_id][operation_idx]

        start_time = max(machine_time[machine_idx], job_time[job_id])
        end_time = start_time + duration_time

        machine_time[machine_idx] = end_time
        job_time[job_id] = end_time

        job_step[job_id] += 1

        gantt_data.append({
            'Máquina': machine_idx,
            'Trabalho': job_id,
            'Início': start_time,
            'Fim': end_time,
            'Duração': duration_time
        })

    makespan = max(job_time) if job_time else 0
    print(f"\nMakespan (Tempo Total de Conclusão): {makespan}")

    # Plotagem do Diagrama de Gantt
    df = pd.DataFrame(gantt_data)

    colors = plt.get_cmap('hsv', k)

    fig, ax = plt.subplots(figsize=(15, 8))

    for i in range(len(df)):
        operation = df.iloc[i]

        cor_job = colors(operation['Trabalho'])

        ax.barh(
            y=operation['Máquina'],
            width=operation['Duração'],
            left=operation['Início'],
            height=0.8,
            align='center',
            color=cor_job,
            edgecolor='black'
        )

        ax.text(
            x=operation['Início'] + operation['Duração'] / 2,
            y=operation['Máquina'],
            s=f"J{operation['Trabalho']}",
            ha='center',
            va='center',
            color='white' if operation['Duração'] > (makespan / 50) else 'black',
            fontweight='bold'
        )

    ax.set_yticks(range(m))
    ax.set_yticklabels([f'Máquina {i}' for i in range(m)])
    ax.set_xlabel('time')
    ax.set_ylabel('Máquina')
    ax.set_title(f'Diagrama de Gantt para Job Shop Scheduling (Makespan: {makespan})')
    ax.grid(axis='x', linestyle='--', alpha=0.7)

    ax.set_xlim(0, makespan)

    legend_handles = [plt.Rectangle((0, 0), 1, 1, fc=colors(i), edgecolor='black') for i in range(k)]
    legend_labels = [f'Trabalho {i}' for i in range(k)]
    ax.legend(legend_handles, legend_labels, title="Trabalhos", loc='upper right')

    plt.tight_layout()
    plt.savefig("resultado.png", dpi=300, bbox_inches="tight")