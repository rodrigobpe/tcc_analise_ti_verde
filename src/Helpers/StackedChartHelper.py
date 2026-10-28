import os
import re
import textwrap
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from Helpers import AnswerHelper
from Enums import AnswerEnum

class StackedChartHelper:
	def __init__(self, output_dir: str = "./resultados/porte"):
		self.__path = "./dados/tcc_dados_normalizados.csv"
		self.__df = pd.read_csv(self.__path)
		self.__answerHelper = AnswerHelper()
		self.__output_dir = output_dir
		self.__size_column = self.__answerHelper.get_key_value(AnswerEnum.G3)
		self.__cmap = plt.get_cmap("YlGn")

	def __get_sizes(self) -> list:
		sizes = self.__df[self.__size_column].dropna().unique()

		return sorted(sizes, key=lambda label: int(re.search(r"\d+", label).group()))

	def __short_size_label(self, label: str) -> str:
		name = label.split("(")[0].replace("Empresa de ", "").replace(" porte", "").replace(" empresa", "").strip().capitalize()
		between = re.search(r"Entre (\d+) e (\d+)", label)
		first_number = re.search(r"\d+", label).group()
		interval = f"{between.group(1)}-{between.group(2)}" if between else f"{first_number}+"

		return f"{name}\n({interval})"

	def __to_numeric(self, series: pd.Series) -> pd.Series:
		return series.map(lambda x: int(str(x)[0]) if pd.notna(x) else None)

	def __get_color(self, level: int):
		return self.__cmap(0.2 + 0.7 * (level - 1) / 4)

	def __draw(self, ax, groups: list, labels: list, shares: list, totals: list, levels: list, positions: list = None, width: float = 0.62):
		positions = positions if positions is not None else list(range(len(groups)))
		bottoms = [0.0] * len(groups)

		for level in levels:
			values = [share.get(level, 0.0) for share in shares]
			bars = ax.bar(positions, values, bottom=bottoms, color=self.__get_color(level), edgecolor="white", linewidth=1.2, width=width, label=labels[level])

			for i, (bar, value) in enumerate(zip(bars, values)):
				if value >= 8:
					color = "white" if level >= 4 else "black"
					ax.text(bar.get_x() + bar.get_width() / 2, bottoms[i] + value / 2, f"{value:.0f}%", ha="center", va="center", fontsize=9, color=color)

			bottoms = [b + v for b, v in zip(bottoms, values)]

		ax.set_xticks(positions)
		ax.set_xticklabels([f"{group}\nn={total}" for group, total in zip(groups, totals)], fontsize=9)
		ax.set_ylim(0, 100)
		ax.set_ylabel("% das respostas")
		ax.spines[["top", "right"]].set_visible(False)

	def __save_question(self, column: str, sizes: list):
		code, question = column.split(" - ", 1)
		data = self.__df[[self.__size_column, column]].dropna()
		data = data.assign(level=self.__to_numeric(data[column]))

		level_labels = {int(label[0]): label for label in data[column].unique()}
		levels = sorted(level_labels)
		shares, totals = [], []

		for size in sizes:
			subset = data[data[self.__size_column] == size]
			counts = subset["level"].value_counts()
			totals.append(len(subset))
			shares.append({level: counts.get(level, 0) / len(subset) * 100 if len(subset) else 0.0 for level in levels})

		fig, ax = plt.subplots(figsize=(11, 5.5))
		self.__draw(ax, [self.__short_size_label(size) for size in sizes], level_labels, shares, totals, levels)

		handles, legend_labels = ax.get_legend_handles_labels()
		ax.legend(handles, [textwrap.fill(label, 48) for label in legend_labels], loc="center left", bbox_to_anchor=(1.0, 0.5), frameon=False, fontsize=9)
		ax.set_title(f"{code} - {textwrap.fill(question, 90)}", fontsize=11, loc="left")

		fig.savefig(os.path.join(self.__output_dir, f"{code}.png"), dpi=200, bbox_inches="tight", facecolor="white")
		plt.close(fig)

	def generate_question_charts(self):
		os.makedirs(self.__output_dir, exist_ok=True)
		sizes = self.__get_sizes()
		columns = self.__answerHelper.get_answers_value_by_multiple_categories(self.__answerHelper.get_available_categories())

		for column in columns:
			self.__save_question(column, sizes)
