import matplotlib.pyplot as plt


def line_plot(
    df,
    x,
    y,
    title,
    xlabel,
    ylabel
):
    plt.figure(figsize=(8,5))

    plt.plot(
        df[x],
        df[y],
        marker="o"
    )

    plt.title(title)

    plt.xlabel(xlabel)

    plt.ylabel(ylabel)

    plt.grid(True)

    plt.show()


def bar_plot(
    x,
    y,
    title,
    xlabel,
    ylabel
):
    plt.figure(figsize=(6,5))

    plt.bar(x, y)

    plt.title(title)

    plt.xlabel(xlabel)

    plt.ylabel(ylabel)

    plt.show()
