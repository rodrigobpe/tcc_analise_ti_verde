from Helpers import AnswerHelper, AnalysisHelper, ChartHelper

answerHelper = AnswerHelper()
analysisHelper = AnalysisHelper()
chartHelper = ChartHelper()

analysisHelper.get_median_and_std_by_answers()
analysisHelper.get_alpha_by_category()
analysisHelper.get_overall_alpha()
chartHelper.generate_pie_charts()