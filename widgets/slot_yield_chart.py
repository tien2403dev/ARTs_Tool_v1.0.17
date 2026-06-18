from matplotlib.figure import Figure
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg

from matplotlib.ticker import MultipleLocator


class SlotYieldChart(
    FigureCanvasQTAgg
):

    def __init__(self):

        self.figure = Figure(
            figsize=(24, 4)
        )

        super().__init__(
            self.figure
        )
        self.setMinimumWidth(
            2500
        )

    def update_chart(
            self,
            slots,
            fails,
            yields,
            eqp,
            handler,
            zone
    ):

        self.figure.clear()

        ax1 = self.figure.add_subplot(
            111
        )

        # =========================
        # FAIL BAR
        # =========================

        max_fail = max(fails) if fails else 0

        ax1.set_ylim(
            0,
            max_fail + 2
        )

        ax1.yaxis.set_major_locator(
            MultipleLocator(2)
        )

        bars = ax1.bar(
            slots,
            fails,
            color="red",
            width=0.5,
            label="Prime FAIL"
        )

        ax1.set_ylabel(
            "Prime FAIL"
        )

        ax1.set_xlabel(
            "Slot"
        )

        ax1.set_xticks(
            slots
        )

        ax1.grid(
            axis="y",
            linestyle="--",
            alpha=0.4
        )

        for bar in bars:

            height = bar.get_height()

            ax1.text(
                bar.get_x()
                + bar.get_width() / 2,
                height + 0.2,
                str(int(height)),
                ha="center",
                fontsize=8
            )

        # =========================
        # YIELD LINE
        # =========================

        ax2 = ax1.twinx()

        ax2.plot(
            slots,
            yields,
            color="blue",
            marker="o",
            linewidth=2,
            label="Prime Yield (%)"
        )

        ax2.set_ylim(
            90,
            100.5
        )

        ax2.set_ylabel(
            "Prime Yield (%)"
        )

        for x, y in zip(
                slots,
                yields
        ):

            if y is None:
                continue

            ax2.annotate(
                f"{y:.2f}",
                (x, y),
                textcoords="offset points",
                xytext=(0, 8),
                ha="center",
                fontsize=8
            )

        # =========================
        # TITLE
        # =========================

        self.figure.suptitle(
            f"Yield Slot on Month | EQP={eqp} | Handler={handler} | Zone={zone}",
            x=0.01,  # sát bên trái
            ha="left",
            fontsize=10,
            fontweight="bold"
        )

        # =========================
        # LEGEND
        # =========================

        h1, l1 = ax1.get_legend_handles_labels()

        h2, l2 = ax2.get_legend_handles_labels()

        ax1.legend(
            h1 + h2,
            l1 + l2,
            loc="upper center",
            bbox_to_anchor=(0.5, 1.08),
            ncol=2
        )
        # Bỏ viền
        for spine in ["top", "left", "right"]:
            ax1.spines[spine].set_visible(False)

        for spine in ["top", "left", "right"]:
            ax2.spines[spine].set_visible(False)

        # Bỏ tick Y
        ax1.tick_params(axis="y", length=0)
        ax2.tick_params(axis="y", length=0)

        # Chỉ giữ grid ngang
        ax1.grid(
            axis="y",
            linestyle="--",
            alpha=0.3
        )

        self.figure.tight_layout()

        self.draw()