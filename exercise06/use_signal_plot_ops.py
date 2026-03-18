import signal_plot_ops as ops
result = ops.load_signal_from_txt("ekg_signal.txt")
average = ops.signal_avg(result)
maximum = ops.signal_max(result)
minimum = ops.signal_min(result)


print(result)
print(f"Průměrná hodnota: {average}")
print(f"Nejmenší hodnota: {minimum}")
print(f"největší hodnota: {maximum}")
ops.plot_signal((result))