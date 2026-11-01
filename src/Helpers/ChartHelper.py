import os
import re
import textwrap
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from Enums import ColorEnum

class ChartHelper:
	def __init__(self, output_dir: str = "./resultados"):
		self.__path = "./dados/tcc_dados_normalizados.csv"
		self.__df = pd.read_csv(self.__path)
		self.__output_dir = output_dir

	def __get_question_columns(self) -> list:
		return [column for column in self.__df.columns if re.match(r"^[A-Z]+\d+ - ", column)]

	def __get_colors(self, labels: list, ordinal: bool) -> list:
		if ordinal:
			scale = ColorEnum.likert()
			return [scale[int(label[0]) - 1] for label in labels]

		cmap = plt.get_cmap("tab20")
		return [cmap(i % 20) for i in range(len(labels))]

	def __save_bar(self, code: str, question: str, counts: pd.Series):
		total = counts.sum()
		labels = [textwrap.fill(str(label), 40) for label in counts.index]
		fig, ax = plt.subplots(figsize=(11, 5.5))
		bars = ax.barh(labels, counts.values / total * 100, color=self.__get_colors(list(counts.index), True), edgecolor="white")

		for bar, count in zip(bars, counts.values):
			ax.text(bar.get_width() + 0.8, bar.get_y() + bar.get_height() / 2, f"{count / total * 100:.1f}% (n={count})", va="center", fontsize=10)

		ax.invert_yaxis()
		ax.set_xlim(0, max(bar.get_width() for bar in bars) * 1.25 + 5)
		ax.set_xlabel("% das respostas")
		ax.tick_params(axis="y", labelsize=9)
		ax.spines[["top", "right"]].set_visible(False)
		ax.set_title(f"{code} - {textwrap.fill(question, 90)}", fontsize=11, loc="left")

		fig.savefig(os.path.join(self.__output_dir, f"{code}.png"), dpi=200, bbox_inches="tight", facecolor="white")
		plt.close(fig)

	def __save_chart(self, column: str):
		code, question = column.split(" - ", 1)
		counts = self.__df[column].dropna().value_counts()
		ordinal = all(str(label)[0].isdigit() and " - " in str(label) for label in counts.index)

		if ordinal:
			return self.__save_bar(code, question, counts.sort_index())

		if code == "G3":
			counts = counts.sort_index(key=lambda labels: labels.map(lambda label: int(re.search(r"\d+", label).group())))
		else:
			counts = counts.sort_values(ascending=False)

		labels = list(counts.index)

		fig, ax = plt.subplots(figsize=(11, 5.5))

		ax.pie(
			counts.values,
			colors=self.__get_colors(labels, ordinal),
			autopct=lambda pct: f"{pct:.1f}%" if pct >= 4 else "",
			startangle=90,
			counterclock=False,
			pctdistance=0.72,
			wedgeprops={"edgecolor": "white", "linewidth": 1.5},
			textprops={"fontsize": 10}
		)

		legend_labels = [f"{textwrap.fill(str(label), 48)}  (n={count})" for label, count in counts.items()]
		ax.legend(legend_labels, loc="center left", bbox_to_anchor=(1.0, 0.5), frameon=False, fontsize=9)
		ax.set_title(f"{code} - {textwrap.fill(question, 90)}", fontsize=11, loc="left")

		fig.savefig(os.path.join(self.__output_dir, f"{code}.png"), dpi=200, bbox_inches="tight", facecolor="white")
		plt.close(fig)

	def generate_charts(self):
		os.makedirs(self.__output_dir, exist_ok=True)

		for column in self.__get_question_columns():
			self.__save_chart(column)
