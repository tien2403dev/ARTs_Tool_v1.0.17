from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg
from matplotlib.figure import Figure
from matplotlib.ticker import FuncFormatter

class HandlerZoneChart(FigureCanvasQTAgg):

    def __init__(self):

        self.fig = Figure(
            figsize=(5, 3),
            dpi=100
        )

        super().__init__(self.fig)

        self.ax1 = self.fig.add_subplot(111)
        self.ax2 = self.ax1.twinx()

        self.fig.subplots_adjust(
            left=0.08,
            right=0.92,
            top=0.85,
            bottom=0.18
        )

    def clear_chart(self):

        self.ax1.clear()
        self.ax2.clear()

        self.draw()

    def plot_data(
            self,
            monthly_data,
            title=""
    ):

        self.ax1.clear()
        self.ax2.clear()

        if not monthly_data:
            self.draw()
            return

        zones = []
        qtys = []
        fails = []
        yields = []

        for row in monthly_data:

            zones.append(row[0])

            qtys.append(
                int(row[1] or 0)
            )

            fails.append(
                int(row[3] or 0)
            )

            yields.append(
                float(
                    str(row[4]).replace(
                        "%",
                        ""
                    )
                )
            )

        # ==================================
        # FAIL BAR
        # ==================================

        bars = self.ax1.bar(
            zones,
            fails,
            width=0.45,
            color="tomato",
            label="Fail"
        )

        # ==================================
        # IN LINE
        # ==================================

        self.ax1.fill_between(
            zones,
            qtys,
            0,
            color="#d8d0c8",
            alpha=0.8,
            edgecolor="royalblue",
            linewidth=1.2,
            label="In"
        )

        self.ax1.plot(
            zones,
            qtys,
            color="royalblue",
            linewidth=1.2
        )

        # ==================================
        # YIELD LINE
        # ==================================

        self.ax2.plot(
            zones,
            yields,
            marker="o",
            linewidth=2.5,
            color="green",
            label="Yield"
        )

        # ==================================
        # LABEL FAIL
        # ==================================

        for bar in bars:

            height = bar.get_height()

            self.ax1.annotate(
                f"{int(height)}",
                (
                    bar.get_x() + bar.get_width() / 2,
                    height
                ),
                textcoords="offset points",
                xytext=(0, 3),
                ha="center",
                fontsize=8
            )



        # ==================================
        # LABEL YIELD
        # ==================================

        for x, y in zip(
                zones,
                yields
        ):

            self.ax2.annotate(
                f"{y:.2f}%",
                (x, y),
                textcoords="offset points",
                xytext=(0, 8),
                ha="center",
                fontsize=8,
                color="green"
            )

        # ==================================
        # SCALE QTY
        # ==================================

        max_qty = max(qtys) if qtys else 0

        if max_qty == 0:
            self.ax1.set_ylim(0, 1)
        else:
            self.ax1.set_ylim(
                0,
                max_qty * 1.15
            )
        self.ax2.yaxis.set_major_formatter(
            FuncFormatter(
                lambda x, pos: f"{x:.2f}%"
            )
        )

        # ==================================
        # SCALE YIELD
        # ==================================

        min_yield = min(yields)
        max_yield = max(yields)

        if min_yield < 95:

            # Yield thấp bất thường
            self.ax2.set_ylim(
                0,
                100
            )

        else:

            # Zoom vào vùng Yield cao
            lower_limit = max(
                min_yield - 0.5,
                95
            )

            self.ax2.set_ylim(
                lower_limit,
                100
            )


        # ==================================
        # TITLE
        # ==================================

        self.ax1.set_title(
            title,
            fontsize=11,
            fontweight="bold"
        )

        self.ax1.set_ylabel(
            ""
        )

        self.ax2.set_ylabel("")

        # ==================================
        # GRID
        # ==================================

        self.ax1.grid(
            axis="y",
            linestyle="",
            alpha=0.3
        )
        self.ax1.spines["top"].set_visible(False)
        self.ax1.spines["left"].set_visible(False)
        self.ax1.spines["right"].set_visible(False)

        self.ax2.spines["top"].set_visible(False)
        self.ax2.spines["left"].set_visible(False)
        self.ax2.spines["right"].set_visible(False)

        self.ax1.grid(
            axis="y",
            linestyle="",
            alpha=0.2
        )



        # ==================================
        # LEGEND TOP
        # ==================================

        h1, l1 = self.ax1.get_legend_handles_labels()
        h2, l2 = self.ax2.get_legend_handles_labels()

        self.ax1.legend(
            h1 + h2,
            l1 + l2,
            loc="upper center",
            bbox_to_anchor=(0.5, 1.12),
            ncol=3,
            frameon=False
        )

        self.draw()