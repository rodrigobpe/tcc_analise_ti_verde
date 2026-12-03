from Helpers import AnswerHelper, AnalysisHelper, CorrelationHelper, ChartHelper, StackedChartHelper
from Enums import CategoryEnum

answerHelper = AnswerHelper()
analysisHelper = AnalysisHelper()
correlationHelper = CorrelationHelper()
chartHelper = ChartHelper()
stackedChartHelper = StackedChartHelper()

analysisHelper.get_median_and_std_by_answers()
analysisHelper.get_alpha_by_category()
analysisHelper.get_overall_alpha()
chartHelper.generate_charts()
stackedChartHelper.generate_question_charts()
correlationHelper.get_spearman_between_impressions()
analysisHelper.get_alpha_without_each_answer(CategoryEnum.I)
correlationHelper.get_spearman_impression_ged()