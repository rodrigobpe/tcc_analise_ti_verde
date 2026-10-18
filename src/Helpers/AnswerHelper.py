from collections import Counter, defaultdict
from Enums import CategoryEnum, AnswerEnum

class AnswerHelper:
	def __init__(self):
		self.__answers = {
			AnswerEnum.G1: { 'value': 'G1 - Em qual estado está localizada a empresa?', 'category': CategoryEnum.G },
			AnswerEnum.G2: { 'value': 'G2 - Em qual área a empresa atua?', 'category': CategoryEnum.G },
			AnswerEnum.G3: { 'value': 'G3 - Qual o porte da empresa?', 'category': CategoryEnum.G },
			AnswerEnum.G4: { 'value': 'G4 - Qual das seguintes opções melhor descreve seu nível de conhecimento com o tema TI Verde?', 'category': CategoryEnum.G },
			AnswerEnum.PC1: { 'value': 'PC1 - Com que frequência a empresa realiza campanhas e treinamentos de conscientização sobre TI Verde para os colaboradores?', 'category': CategoryEnum.PC },
			AnswerEnum.PC2: { 'value': 'PC2 - O quão importante a empresa considera a sustentabilidade e as práticas de TI Verde?', 'category': CategoryEnum.PC },
			AnswerEnum.PC3: { 'value': 'PC3 - Qual o grau de importância atribuído pela organização referente à seleção de fornecedores detentores de certificações ambientais?', 'category': CategoryEnum.PC },
			AnswerEnum.PC4: { 'value': 'PC4 - O quão ativo é o envolvimento da área de TI em comitês ou grupos de trabalho relacionados à sustentabilidade?', 'category': CategoryEnum.PC },
			AnswerEnum.DV1: { 'value': 'DV1 - Em termos percentuais, qual a representatividade dos servidores virtualizados em relação à infraestrutura total da empresa?', 'category': CategoryEnum.DV },
			AnswerEnum.DV2: { 'value': 'DV2 - A empresa planeja realizar a migração de servidores para a nuvem?', 'category': CategoryEnum.DV },
			AnswerEnum.DR1: { 'value': 'DR1 - Com que frequência a empresa realiza a reciclagem de peças, cartuchos e equipamentos de TI?', 'category': CategoryEnum.DR },
			AnswerEnum.DR2: { 'value': 'DR2 - Com que frequência a empresa doa ou destina equipamentos de TI ainda funcionais para instituições, ONGs ou programas sociais?', 'category': CategoryEnum.DR },
			AnswerEnum.DR3: { 'value': 'DR3 - A empresa estabelece parcerias ou fornece incentivos para empresas recicladoras de equipamentos eletrônicos?', 'category': CategoryEnum.DR },
			AnswerEnum.DR4: { 'value': 'DR4 - Qual o nível de organização do processo de coleta e descarte dos equipamentos de TI obsoletos ou danificados?', 'category': CategoryEnum.DR },
			AnswerEnum.DR5: { 'value': 'DR5 - A empresa possui pontos de coleta específicos para o descarte de resíduos eletrônicos?', 'category': CategoryEnum.DR },
			AnswerEnum.FE1: { 'value': 'FE1 - Qual o percentual aproximado de energia renovável (solar, eólica, etc.) utilizado na empresa?', 'category': CategoryEnum.FE },
			AnswerEnum.FE2: {'value': 'FE2 - A empresa tem planos para aumentar o uso de energias renováveis?', 'category': CategoryEnum.FE },
			AnswerEnum.FE3: {'value': 'FE3 - A empresa possui ou está em processo de obtenção de certificações ambientais relacionadas ao uso de energia?', 'category': CategoryEnum.FE },
			AnswerEnum.HW1: { 'value': 'HW1 - Com que frequência a empresa realiza manutenção preventiva em equipamentos de TI para prolongar sua vida útil?', 'category': CategoryEnum.HW },
			AnswerEnum.HW2: { 'value': 'HW2 - Com que frequência a empresa escolhe fazer upgrade de equipamentos (aumento de memória, HD/SSD, etc.) ao invés de substituir completamente?', 'category': CategoryEnum.HW },
			AnswerEnum.HW3: { 'value': 'HW3 - Ao adquirir novos equipamentos de TI, qual o nível de prioridade que a empresa dá à eficiência energética (selo Energy Star, EPEAT, Procel, etc.)?', 'category': CategoryEnum.HW },
			AnswerEnum.I1: { 'value': 'I1 - A empresa utiliza serviços terceirizados de impressões?', 'category': CategoryEnum.I },
			AnswerEnum.I2: { 'value': 'I2 - Quão restritivas são as políticas de impressão da empresa?', 'category': CategoryEnum.I },
			AnswerEnum.I3: { 'value': 'I3 - Qual o estágio de digitalização de processos e documentos na empresa?', 'category': CategoryEnum.I }, 
			AnswerEnum.GED1: { 'value': 'GED1 - A empresa possui ou está em processo de implementação de um sistema de Gestão Eletrônica de Documentos (GED)?', 'category': CategoryEnum.GED },
			AnswerEnum.GED2: { 'value': 'GED2 - Qual o percentual de processos de aprovação e assinatura de documentos que acontecem de forma totalmente eletrônica?', 'category': CategoryEnum.GED },
		}

		self.__black_list_answers: list[AnswerEnum] = [AnswerEnum.G1, AnswerEnum.G2, AnswerEnum.G3]
		self.__black_list_categories: list[CategoryEnum] = [CategoryEnum.G]

	def get_by_key(self, key: AnswerEnum) -> str:
		return self.__answers.get(key)

	def get_key_value(self, key: AnswerEnum) -> str:
		return self.__answers.get(key).get("value")
	
	def get_key_category(self, key: AnswerEnum) -> str:
		return self.__answers.get(key).get("category")

	def get_answers_by_category(self, category: CategoryEnum) -> list:
		filtered_keys = [
			key for key, data in self.__answers.items()
			if data['category'] == category
		]

		return filtered_keys

	def get_answers_value_by_category(self, category: CategoryEnum) -> list:
		return [
			data["value"] for data in self.__answers.values()
			if data["category"] == category
		]

	def	get_answers_value_by_multiple_categories(self, categories: list[CategoryEnum]) -> list:
		results = []

		for category in categories:
			results.extend(self.get_answers_value_by_category(category))

		return results

	def get_answers_grouped_by_categories(self, categories: list[CategoryEnum]) -> dict:
		grouped = defaultdict(list)

		for data in self.__answers.values():
			current_category = data["category"]

			if (current_category in categories): grouped[current_category.value].append(data["value"])

		return dict(grouped)

	def get_available_answers(self):
		return [self.get_key_value(answer) for answer in self.__answers if answer not in self.__black_list_answers]

	def get_available_categories(self):
		return [category for category in CategoryEnum if category not in self.__black_list_categories]

	def count_all(self) -> int:
		return len(self.__answers)

	def count_by_categories(self) -> dict:
		categories = [data['category'].value for data in self.__answers.values()]

		return dict(Counter(categories))


		