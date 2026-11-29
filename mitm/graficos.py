import matplotlib.pyplot as plt

delay = [0, 50, 150, 300, 600, 1000]
thr_delay = [9278.07, 19.19, 6.43, 3.22, 1.61, 0.0]

loss = [0, 5, 15, 30, 50, 70]
thr_loss = [9278.07, 72.01, 20.58, 13.12, 1.48, 0.0]

fig, ax = plt.subplots()
ax.plot(delay, thr_delay, marker='o')
ax.set_xlabel("Delay (ms)")
ax.set_ylabel("Throughput (queries/s)")
ax.set_title("Delay vs Throughput")
ax.set_yscale('log')
fig.savefig("delay_vs_throughput.png", dpi=150, bbox_inches='tight')

fig2, ax2 = plt.subplots()
ax2.plot(loss, thr_loss, marker='o', color='orange')
ax2.set_xlabel("Pérdida de paquetes (%)")
ax2.set_ylabel("Throughput (queries/s)")
ax2.set_title("Packet Loss vs Throughput")
ax2.set_yscale('log')
fig2.savefig("loss_vs_throughput.png", dpi=150, bbox_inches='tight')

print("Gráficos guardados")
