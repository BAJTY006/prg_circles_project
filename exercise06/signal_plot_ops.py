def load_signal_from_txt(path):
    with open (path, mode = "r") as ekg_signals:
        ekg_list = []
        for signal in ekg_signals:
            ekg_list.append(float(signal.strip()))
    return ekg_list

def signal_min(values):
    return min(values)

def signal_max(values):
    return max(values)

def signal_avg(values):
    average = sum(values) / len(values)
    return average

def plot_signal(values):
    import matplotlib.pyplot as plt
    plt.plot(values)
    plt.show()


if __name__ == "__main__":
    result = load_signal_from_txt("ekg_signal.txt")
    average = signal_avg(result)
    maximum = signal_max(result)
    minimum = signal_min(result)

    print(result)
    print(f"Průměrná hodnota: {average}")
    print(f"Nejmenší hodnota: {minimum}")
    print(f"největší hodnota: {maximum}")
    plot_signal((result))

