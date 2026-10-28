from Helpers import AnswerHelper, AnalysisHelper, ChartHelper, StackedChartHelper

answerHelper = AnswerHelper()
analysisHelper = AnalysisHelper()
chartHelper = ChartHelper()
stackedChartHelper = StackedChartHelper()

analysisHelper.get_median_and_std_by_answers()
analysisHelper.get_alpha_by_category()
analysisHelper.get_overall_alpha()
chartHelper.generate_pie_charts()
stackedChartHelper.generate_question_charts()