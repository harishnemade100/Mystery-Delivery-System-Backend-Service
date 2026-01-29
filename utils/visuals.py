import matplotlib.pyplot as plt

def draw_frame(frame):
    fig, ax = plt.subplots()

    for aid, agent in frame["agents"].items():
        ax.scatter(agent["pos"][0], agent["pos"][1])
        ax.text(agent["pos"][0], agent["pos"][1], aid)

    pkg = frame["package"]
    ax.scatter(pkg["dest"][0], pkg["dest"][1], marker="x")
    ax.text(pkg["dest"][0], pkg["dest"][1], pkg["id"])

    ax.set_xlim(0, 12)
    ax.set_ylim(0, 12)
    ax.set_title("FastBox Simulation")

    return fig
