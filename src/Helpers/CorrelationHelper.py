import itertools
import pandas as pd
from scipy.stats import spearmanr
from Helpers import AnswerHelper
from Enums import AnswerEnum

class CorrelationHelper:
	def __init__(self):
		self.__path = "./dados/tcc_dados_normalizados.csv"
		self.__df = pd.read_csv(self.__path)
		self.__answerHelper = AnswerHelper()
		self.__impressions = [AnswerEnum.I1, AnswerEnum.I2, AnswerEnum.I3]
		self.__ged = [AnswerEnum.GED1, AnswerEnum.GED2]

	def __to_numeric_df(self, answers: list[AnswerEnum]) -> pd.DataFrame:
		columns = [self.__answerHelper.get_key_value(answer) for answer in answers]
		df = self.__df[columns].map(lambda x: float(str(x)[0]) if pd.notna(x) else None)
		df.columns = [answer.value for answer in answers]

		return df

	def get_spearman_between_impressions(self):
		df = self.__to_numeric_df(self.__impressions)
		rows = []

		for a, b in itertools.combinations(df.columns, 2):
			pair = df[[a, b]].dropna()
			rho, p = spearmanr(pair[a], pair[b])

			rows.append({
				'Par': f"{a} x {b}",
				'rho': round(rho, 3),
				'p-valor': round(p, 3)
			})

		print(pd.DataFrame(rows).to_string(index=False))

	def get_spearman_impression_ged(self):
		df = self.__to_numeric_df(self.__impressions + self.__ged)
		impressions = [answer.value for answer in self.__impressions]
		ged = [answer.value for answer in self.__ged]

		rho = pd.DataFrame(index=impressions, columns=ged, dtype=float)
		p_value = pd.DataFrame(index=impressions, columns=ged, dtype=float)

		for i in impressions:
			for g in ged:
				pair = df[[i, g]].dropna()
				rho.loc[i, g], p_value.loc[i, g] = spearmanr(pair[i], pair[g])

		print("Spearman (rho)")
		print(rho.round(3))
		print("Spearman (p-valor)")
		print(p_value.round(4))
