import pandas as pd
import pingouin as pg
from Helpers import AnswerHelper
from Enums import CategoryEnum

class AnalysisHelper:
	def __init__(self):
		self.__path = "./dados/tcc_dados_normalizados.csv"
		self.__df = pd.read_csv(self.__path)
		self.__answerHelper = AnswerHelper()

	def __to_available_df(self) -> pd.DataFrame:
		return self.__df[self.__answerHelper.get_available_answers()]

	def __to_numeric_df(self, df: pd.DataFrame) -> pd.DataFrame:
		return df.map(lambda x: float(str(x)[0]) if pd.notna(x) else None)

	def get_median_and_std_by_answers(self):
		df = self.__to_numeric_df(self.__to_available_df())

		result = pd.DataFrame({
			'Mediana': df.median(),
			'Desvio padrão': df.std()
		})

		print(result)

	def get_alpha_by_category(self):
		rows = []

		for category in self.__answerHelper.get_available_categories():
			columns = self.__answerHelper.get_answers_value_by_category(category)
			df = self.__to_numeric_df(self.__df[columns]).dropna()
			alpha, ci = pg.cronbach_alpha(data=df)

			rows.append({
				'Categoria': category.value,
				'Itens': len(columns),
				'Respondentes': len(df),
				'Alfa de Cronbach': round(alpha, 3),
				'IC 95%': f"[{ci[0]:.3f}, {ci[1]:.3f}]"
			})

		print(pd.DataFrame(rows).to_string(index=False))

	def get_alpha_without_each_answer(self, category: CategoryEnum):
		columns = self.__answerHelper.get_answers_value_by_category(category)
		df = self.__to_numeric_df(self.__df[columns]).dropna()
		rows = []

		for column in columns:
			alpha, _ = pg.cronbach_alpha(data=df.drop(columns=column))

			rows.append({
				'Item excluído': column.split(' - ')[0],
				'Alfa de Cronbach': round(alpha, 3)
			})

		print(pd.DataFrame(rows).to_string(index=False))

	def get_overall_alpha(self):
		columns = self.__answerHelper.get_answers_value_by_multiple_categories(self.__answerHelper.get_available_categories())
		df = self.__to_numeric_df(self.__df[columns]).dropna()
		alpha, ci = pg.cronbach_alpha(data=df)

		result = pd.DataFrame([{
			'Items': df.shape[1],
			'Respondentes': len(df),
			'Alfa de Cronbach': round(alpha, 3),
			'IC 95%': f"[{ci[0]:.3f}, {ci[1]:.3f}]"
		}])

		print(result.to_string(index=False))
