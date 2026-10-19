import os
import re
import textwrap
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

class ChartHelper:
	def __init__(self, output_dir: str = "./resultados"):
		self.__path = "./dados/tcc_dados_normalizados.csv"
		self.__df = pd.read_csv(self.__path)
		self.__output_dir = output_dir

	def __get_question_columns(self) -> list:
		return [column for column in self.__df.columns if re.match(r"^[A-Z]+\d+ - ", column)]

	def __get_colors(self, labels: list, ordinal: bool) -> list:
		if ordinal:
			cmap = plt.get_cmap("YlGn")
			return [cmap(0.2 + 0.7 * (int(label[0]) - 1) / 4) for label in labels]

		cmap = plt.get_cmap("tab20")
		return [cmap(i % 20) for i in range(len(labels))]

	def __save_pie(self, column: str):
		code, question = column.split(" - ", 1)
		counts = self.__df[column].dropna().value_counts()
		ordinal = all(str(label)[0].isdigit() and " - " in str(label) for label in counts.index)

		if ordinal:
			counts = counts.sort_index()
		elif code == "G3":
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

	def generate_pie_charts(self):
		os.makedirs(self.__output_dir, exist_ok=True)

		for column in self.__get_question_columns():
			self.__save_pie(column)
