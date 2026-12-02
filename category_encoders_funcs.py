"""مولّد تلقائياً — مكتبة category_encoders لـ APL.

ترميز المتغيرات الفئوية.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية category_encoders، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CATEGORY_ENCODERS_FUNCS = {
    "كاتيجوري_أساس_كونتراست_ينكودير_أساس_كونتراست_ينكودير": "category_encoders.base_contrast_encoder.BaseContrastEncoder",
    "كاتيجوري_أساس_كونتراست_ينكودير_أساس_كونتراست_ينكودير_ترانسفورم_كونتراست_كودينج": "category_encoders.base_contrast_encoder.BaseContrastEncoder.transform_contrast_coding",
    "كاتيجوري_أساس_كونتراست_ينكودير_أساس_كونتراست_ينكودير_جلب_كونتراست_ماتريكس": "category_encoders.base_contrast_encoder.BaseContrastEncoder.get_contrast_matrix",
    "كاتيجوري_أساس_كونتراست_ينكودير_أساس_كونتراست_ينكودير_ضبط_ترانسفورم_ريكويست": "category_encoders.base_contrast_encoder.BaseContrastEncoder.set_transform_request",
    "كاتيجوري_أساس_كونتراست_ينكودير_أساس_كونتراست_ينكودير_فيت_كونتراست_كودينج": "category_encoders.base_contrast_encoder.BaseContrastEncoder.fit_contrast_coding",
    "كاتيجوري_باسين_أساس_N_ينكودير": "category_encoders.basen.BaseNEncoder",
    "كاتيجوري_باسين_أساس_N_ينكودير_باسين_إلى_ينتيجير": "category_encoders.basen.BaseNEncoder.basen_to_integer",
    "كاتيجوري_باسين_أساس_N_ينكودير_باسين_ينكود": "category_encoders.basen.BaseNEncoder.basen_encode",
    "كاتيجوري_باسين_أساس_N_ينكودير_رقم_إلى_أساس": "category_encoders.basen.BaseNEncoder.number_to_base",
    "كاتيجوري_باسين_أساس_N_ينكودير_ضبط_ترانسفورم_ريكويست": "category_encoders.basen.BaseNEncoder.set_transform_request",
    "كاتيجوري_باسين_أساس_N_ينكودير_ضبط_ينفيرس_ترانسفورم_ريكويست": "category_encoders.basen.BaseNEncoder.set_inverse_transform_request",
    "كاتيجوري_باسين_أساس_N_ينكودير_فيت_أساس_ن_ينكودينج": "category_encoders.basen.BaseNEncoder.fit_base_n_encoding",
    "كاتيجوري_باسين_أساس_N_ينكودير_كالك_ريكويريد_ديجيتس": "category_encoders.basen.BaseNEncoder.calc_required_digits",
    "كاتيجوري_باسين_أساس_N_ينكودير_كول_ترانسفورم": "category_encoders.basen.BaseNEncoder.col_transform",
    "كاتيجوري_باسين_أساس_N_ينكودير_ينفيرس_ترانسفورم": "category_encoders.basen.BaseNEncoder.inverse_transform",
    "كاتيجوري_باكوارد_فرق_باكوارد_فرق_ينكودير": "category_encoders.backward_difference.BackwardDifferenceEncoder",
    "كاتيجوري_باكوارد_فرق_باكوارد_فرق_ينكودير_جلب_كونتراست_ماتريكس": "category_encoders.backward_difference.BackwardDifferenceEncoder.get_contrast_matrix",
    "كاتيجوري_باكوارد_فرق_باكوارد_فرق_ينكودير_ضبط_ترانسفورم_ريكويست": "category_encoders.backward_difference.BackwardDifferenceEncoder.set_transform_request",
    "كاتيجوري_بيناري_بيناري_ينكودير": "category_encoders.binary.BinaryEncoder",
    "كاتيجوري_بيناري_بيناري_ينكودير_ضبط_ترانسفورم_ريكويست": "category_encoders.binary.BinaryEncoder.set_transform_request",
    "كاتيجوري_بيناري_بيناري_ينكودير_ضبط_ينفيرس_ترانسفورم_ريكويست": "category_encoders.binary.BinaryEncoder.set_inverse_transform_request",
    "كاتيجوري_تارجيت_ينكودير_تارجيت_ينكودير": "category_encoders.target_encoder.TargetEncoder",
    "كاتيجوري_تارجيت_ينكودير_تارجيت_ينكودير_تارجيت_ينكود": "category_encoders.target_encoder.TargetEncoder.target_encode",
    "كاتيجوري_تارجيت_ينكودير_تارجيت_ينكودير_ضبط_ترانسفورم_ريكويست": "category_encoders.target_encoder.TargetEncoder.set_transform_request",
    "كاتيجوري_تارجيت_ينكودير_تارجيت_ينكودير_فيت_تارجيت_ينكودينج": "category_encoders.target_encoder.TargetEncoder.fit_target_encoding",
    "كاتيجوري_ترتيبي_ترتيبي_ينكودير": "category_encoders.ordinal.OrdinalEncoder",
    "كاتيجوري_ترتيبي_ترتيبي_ينكودير_ترتيبي_ينكودينج": "category_encoders.ordinal.OrdinalEncoder.ordinal_encoding",
    "كاتيجوري_ترتيبي_ترتيبي_ينكودير_ضبط_ترانسفورم_ريكويست": "category_encoders.ordinal.OrdinalEncoder.set_transform_request",
    "كاتيجوري_ترتيبي_ترتيبي_ينكودير_ضبط_ينفيرس_ترانسفورم_ريكويست": "category_encoders.ordinal.OrdinalEncoder.set_inverse_transform_request",
    "كاتيجوري_ترتيبي_ترتيبي_ينكودير_ينفيرس_ترانسفورم": "category_encoders.ordinal.OrdinalEncoder.inverse_transform",
    "كاتيجوري_جاميس_ستين_جاميس_ستين_ينكودير": "category_encoders.james_stein.JamesSteinEncoder",
    "كاتيجوري_جاميس_ستين_جاميس_ستين_ينكودير_ضبط_ترانسفورم_ريكويست": "category_encoders.james_stein.JamesSteinEncoder.set_transform_request",
    "كاتيجوري_جري_جري_ينكودير": "category_encoders.gray.GrayEncoder",
    "كاتيجوري_جري_جري_ينكودير_باسين_إلى_ينتيجير": "category_encoders.gray.GrayEncoder.basen_to_integer",
    "كاتيجوري_جري_جري_ينكودير_جري_كود": "category_encoders.gray.GrayEncoder.gray_code",
    "كاتيجوري_جري_جري_ينكودير_ضبط_ترانسفورم_ريكويست": "category_encoders.gray.GrayEncoder.set_transform_request",
    "كاتيجوري_جري_جري_ينكودير_ضبط_ينفيرس_ترانسفورم_ريكويست": "category_encoders.gray.GrayEncoder.set_inverse_transform_request",
    "كاتيجوري_جلم_GLMM_ينكودير": "category_encoders.glmm.GLMMEncoder",
    "كاتيجوري_جلم_GLMM_ينكودير_ضبط_ترانسفورم_ريكويست": "category_encoders.glmm.GLMMEncoder.set_transform_request",
    "كاتيجوري_رانخوت_رانك_هوت_ينكودير": "category_encoders.rankhot.RankHotEncoder",
    "كاتيجوري_رانخوت_رانك_هوت_ينكودير_جينيرات_مابينج": "category_encoders.rankhot.RankHotEncoder.generate_mapping",
    "كاتيجوري_رانخوت_رانك_هوت_ينكودير_ضبط_ترانسفورم_ريكويست": "category_encoders.rankhot.RankHotEncoder.set_transform_request",
    "كاتيجوري_رانخوت_رانك_هوت_ينكودير_ضبط_ينفيرس_ترانسفورم_ريكويست": "category_encoders.rankhot.RankHotEncoder.set_inverse_transform_request",
    "كاتيجوري_رانخوت_رانك_هوت_ينكودير_ينفيرس_ترانسفورم": "category_encoders.rankhot.RankHotEncoder.inverse_transform",
    "كاتيجوري_عدد_تارجيت_عدد_تارجيت_ينكودير": "category_encoders.count_target.CountTargetEncoder",
    "كاتيجوري_عدد_تارجيت_عدد_تارجيت_ينكودير_ضبط_ترانسفورم_ريكويست": "category_encoders.count_target.CountTargetEncoder.set_transform_request",
    "كاتيجوري_عدد_عدد_ينكودير": "category_encoders.count.CountEncoder",
    "كاتيجوري_عدد_عدد_ينكودير_ضبط_ترانسفورم_ريكويست": "category_encoders.count.CountEncoder.set_transform_request",
    "كاتيجوري_عدد_عدد_ينكودير_كومبين_أدنى_كاتيجوريس": "category_encoders.count.CountEncoder.combine_min_categories",
    "كاتيجوري_غلاف_كثير_حدود_غلاف": "category_encoders.wrapper.PolynomialWrapper",
    "كاتيجوري_غلاف_كثير_حدود_غلاف_ترانسفورم": "category_encoders.wrapper.PolynomialWrapper.transform",
    "كاتيجوري_غلاف_كثير_حدود_غلاف_فيت": "category_encoders.wrapper.PolynomialWrapper.fit",
    "كاتيجوري_غلاف_كثير_حدود_غلاف_فيت_ترانسفورم": "category_encoders.wrapper.PolynomialWrapper.fit_transform",
    "كاتيجوري_غلاف_نيستيد_CV_غلاف": "category_encoders.wrapper.NestedCVWrapper",
    "كاتيجوري_غلاف_نيستيد_CV_غلاف_ترانسفورم": "category_encoders.wrapper.NestedCVWrapper.transform",
    "كاتيجوري_غلاف_نيستيد_CV_غلاف_فيت": "category_encoders.wrapper.NestedCVWrapper.fit",
    "كاتيجوري_غلاف_نيستيد_CV_غلاف_فيت_ترانسفورم": "category_encoders.wrapper.NestedCVWrapper.fit_transform",
    "كاتيجوري_كات_بوست_كات_بوست_ينكودير": "category_encoders.cat_boost.CatBoostEncoder",
    "كاتيجوري_كات_بوست_كات_بوست_ينكودير_ضبط_ترانسفورم_ريكويست": "category_encoders.cat_boost.CatBoostEncoder.set_transform_request",
    "كاتيجوري_كثير_حدود_كثير_حدود_ينكودير": "category_encoders.polynomial.PolynomialEncoder",
    "كاتيجوري_كثير_حدود_كثير_حدود_ينكودير_جلب_كونتراست_ماتريكس": "category_encoders.polynomial.PolynomialEncoder.get_contrast_matrix",
    "كاتيجوري_كثير_حدود_كثير_حدود_ينكودير_ضبط_ترانسفورم_ريكويست": "category_encoders.polynomial.PolynomialEncoder.set_transform_request",
    "كاتيجوري_كوانتيل_ينكودير_سوماري_ينكودير": "category_encoders.quantile_encoder.SummaryEncoder",
    "كاتيجوري_كوانتيل_ينكودير_سوماري_ينكودير_ترانسفورم": "category_encoders.quantile_encoder.SummaryEncoder.transform",
    "كاتيجوري_كوانتيل_ينكودير_سوماري_ينكودير_جلب_فيتور_ناميس": "category_encoders.quantile_encoder.SummaryEncoder.get_feature_names",
    "كاتيجوري_كوانتيل_ينكودير_سوماري_ينكودير_جلب_فيتور_ناميس_اوت": "category_encoders.quantile_encoder.SummaryEncoder.get_feature_names_out",
    "كاتيجوري_كوانتيل_ينكودير_سوماري_ينكودير_جلب_فيتور_ناميس_ين": "category_encoders.quantile_encoder.SummaryEncoder.get_feature_names_in",
    "كاتيجوري_كوانتيل_ينكودير_سوماري_ينكودير_ضبط_ترانسفورم_ريكويست": "category_encoders.quantile_encoder.SummaryEncoder.set_transform_request",
    "كاتيجوري_كوانتيل_ينكودير_سوماري_ينكودير_فيت": "category_encoders.quantile_encoder.SummaryEncoder.fit",
    "كاتيجوري_كوانتيل_ينكودير_سوماري_ينكودير_فيت_ترانسفورم": "category_encoders.quantile_encoder.SummaryEncoder.fit_transform",
    "كاتيجوري_كوانتيل_ينكودير_كوانتيل_ينكودير": "category_encoders.quantile_encoder.QuantileEncoder",
    "كاتيجوري_كوانتيل_ينكودير_كوانتيل_ينكودير_ضبط_ترانسفورم_ريكويست": "category_encoders.quantile_encoder.QuantileEncoder.set_transform_request",
    "كاتيجوري_كوانتيل_ينكودير_كوانتيل_ينكودير_فيت_كوانتيل_ينكودينج": "category_encoders.quantile_encoder.QuantileEncoder.fit_quantile_encoding",
    "كاتيجوري_كوانتيل_ينكودير_كوانتيل_ينكودير_كوانتيل_ينكود": "category_encoders.quantile_encoder.QuantileEncoder.quantile_encode",
    "كاتيجوري_ليف_واحد_اوت_ليف_واحد_اوت_ينكودير": "category_encoders.leave_one_out.LeaveOneOutEncoder",
    "كاتيجوري_ليف_واحد_اوت_ليف_واحد_اوت_ينكودير_ترانسفورم_ليف_واحد_اوت": "category_encoders.leave_one_out.LeaveOneOutEncoder.transform_leave_one_out",
    "كاتيجوري_ليف_واحد_اوت_ليف_واحد_اوت_ينكودير_ضبط_ترانسفورم_ريكويست": "category_encoders.leave_one_out.LeaveOneOutEncoder.set_transform_request",
    "كاتيجوري_ليف_واحد_اوت_ليف_واحد_اوت_ينكودير_فيت_ليف_واحد_اوت": "category_encoders.leave_one_out.LeaveOneOutEncoder.fit_leave_one_out",
    "كاتيجوري_م_يستيمات_M_يستيمات_ينكودير": "category_encoders.m_estimate.MEstimateEncoder",
    "كاتيجوري_م_يستيمات_M_يستيمات_ينكودير_ضبط_ترانسفورم_ريكويست": "category_encoders.m_estimate.MEstimateEncoder.set_transform_request",
    "كاتيجوري_مجموع_كودينج_مجموع_ينكودير": "category_encoders.sum_coding.SumEncoder",
    "كاتيجوري_مجموع_كودينج_مجموع_ينكودير_جلب_كونتراست_ماتريكس": "category_encoders.sum_coding.SumEncoder.get_contrast_matrix",
    "كاتيجوري_مجموع_كودينج_مجموع_ينكودير_ضبط_ترانسفورم_ريكويست": "category_encoders.sum_coding.SumEncoder.set_transform_request",
    "كاتيجوري_مولتي_هوت_مولتي_هوت_ينكودير": "category_encoders.multi_hot.MultiHotEncoder",
    "كاتيجوري_مولتي_هوت_مولتي_هوت_ينكودير_ضبط_ترانسفورم_ريكويست": "category_encoders.multi_hot.MultiHotEncoder.set_transform_request",
    "كاتيجوري_هاشينج_هاشينج_ينكودير": "category_encoders.hashing.HashingEncoder",
    "كاتيجوري_هاشينج_هاشينج_ينكودير_ضبط_ترانسفورم_ريكويست": "category_encoders.hashing.HashingEncoder.set_transform_request",
    "كاتيجوري_هاشينج_هاشينج_ينكودير_هاش_مقطع": "category_encoders.hashing.HashingEncoder.hash_chunk",
    "كاتيجوري_هاشينج_هاشينج_ينكودير_هاشينج_تريك": "category_encoders.hashing.HashingEncoder.hashing_trick",
    "كاتيجوري_هاشينج_هاشينج_ينكودير_هاشينج_تريك_ويث_نب_باراليل": "category_encoders.hashing.HashingEncoder.hashing_trick_with_np_parallel",
    "كاتيجوري_هاشينج_هاشينج_ينكودير_هاشينج_تريك_ويث_نب_نو_باراليل": "category_encoders.hashing.HashingEncoder.hashing_trick_with_np_no_parallel",
    "كاتيجوري_هيلميرت_هيلميرت_ينكودير": "category_encoders.helmert.HelmertEncoder",
    "كاتيجوري_هيلميرت_هيلميرت_ينكودير_جلب_كونتراست_ماتريكس": "category_encoders.helmert.HelmertEncoder.get_contrast_matrix",
    "كاتيجوري_هيلميرت_هيلميرت_ينكودير_ضبط_ترانسفورم_ريكويست": "category_encoders.helmert.HelmertEncoder.set_transform_request",
    "كاتيجوري_واحد_هوت_واحد_هوت_ينكودير": "category_encoders.one_hot.OneHotEncoder",
    "كاتيجوري_واحد_هوت_واحد_هوت_ينكودير_اعكس_دوميس": "category_encoders.one_hot.OneHotEncoder.reverse_dummies",
    "كاتيجوري_واحد_هوت_واحد_هوت_ينكودير_جلب_دوميس": "category_encoders.one_hot.OneHotEncoder.get_dummies",
    "كاتيجوري_واحد_هوت_واحد_هوت_ينكودير_جينيرات_مابينج": "category_encoders.one_hot.OneHotEncoder.generate_mapping",
    "كاتيجوري_واحد_هوت_واحد_هوت_ينكودير_ضبط_ترانسفورم_ريكويست": "category_encoders.one_hot.OneHotEncoder.set_transform_request",
    "كاتيجوري_واحد_هوت_واحد_هوت_ينكودير_ضبط_ينفيرس_ترانسفورم_ريكويست": "category_encoders.one_hot.OneHotEncoder.set_inverse_transform_request",
    "كاتيجوري_واحد_هوت_واحد_هوت_ينكودير_ينفيرس_ترانسفورم": "category_encoders.one_hot.OneHotEncoder.inverse_transform",
    "كاتيجوري_وتيلس_أساس_ينكودير": "category_encoders.utils.BaseEncoder",
    "كاتيجوري_وتيلس_أساس_ينكودير_جلب_فيتور_ناميس": "category_encoders.utils.BaseEncoder.get_feature_names",
    "كاتيجوري_وتيلس_أساس_ينكودير_جلب_فيتور_ناميس_اوت": "category_encoders.utils.BaseEncoder.get_feature_names_out",
    "كاتيجوري_وتيلس_أساس_ينكودير_جلب_فيتور_ناميس_ين": "category_encoders.utils.BaseEncoder.get_feature_names_in",
    "كاتيجوري_وتيلس_أساس_ينكودير_فيت": "category_encoders.utils.BaseEncoder.fit",
    "كاتيجوري_وتيلس_بويلد_أدنى_جمّع_طبّق": "category_encoders.utils.build_min_group_map",
    "كاتيجوري_وتيلس_جلب_جينيراتيد_كولس": "category_encoders.utils.get_generated_cols",
    "كاتيجوري_وتيلس_جلب_دوكسترينج_اوتبوت_شاب": "category_encoders.utils.get_docstring_output_shape",
    "كاتيجوري_وتيلس_جلب_كاتيجوريكال_كولس": "category_encoders.utils.get_categorical_cols",
    "كاتيجوري_وتيلس_سطّح_اعكس_قاموس": "category_encoders.utils.flatten_reverse_dict",
    "كاتيجوري_وتيلس_سوبيرفيسيد_ترانسفورمير_ميكسين": "category_encoders.utils.SupervisedTransformerMixin",
    "كاتيجوري_وتيلس_سوبيرفيسيد_ترانسفورمير_ميكسين_ترانسفورم": "category_encoders.utils.SupervisedTransformerMixin.transform",
    "كاتيجوري_وتيلس_سوبيرفيسيد_ترانسفورمير_ميكسين_فيت_ترانسفورم": "category_encoders.utils.SupervisedTransformerMixin.fit_transform",
    "كاتيجوري_وتيلس_فاليدات_سكالار_هاندل_قيمة": "category_encoders.utils.validate_scalar_handle_value",
    "كاتيجوري_وتيلس_فيناليز_ينكودينج_مابينج": "category_encoders.utils.finalize_encoding_mapping",
    "كاتيجوري_وتيلس_كونفيرت_كولس_إلى_قائمة": "category_encoders.utils.convert_cols_to_list",
    "كاتيجوري_وتيلس_كونفيرت_ينبوت": "category_encoders.utils.convert_input",
    "كاتيجوري_وتيلس_كونفيرت_ينبوت_فيكتور": "category_encoders.utils.convert_input_vector",
    "كاتيجوري_وتيلس_كونفيرت_ينبوتس": "category_encoders.utils.convert_inputs",
    "كاتيجوري_وتيلس_هل_كاتيجوري": "category_encoders.utils.is_category",
    "كاتيجوري_وتيلس_ونسوبيرفيسيد_ترانسفورمير_ميكسين": "category_encoders.utils.UnsupervisedTransformerMixin",
    "كاتيجوري_وتيلس_ونسوبيرفيسيد_ترانسفورمير_ميكسين_ترانسفورم": "category_encoders.utils.UnsupervisedTransformerMixin.transform",
    "كاتيجوري_وتيلس_يفالوات_هاندل_كالابل": "category_encoders.utils.evaluate_handle_callable",
    "كاتيجوري_وتيلس_ينكودير_تاجس": "category_encoders.utils.EncoderTags",
    "كاتيجوري_وتيلس_ينكودير_تاجس_فروم_سك_تاجس": "category_encoders.utils.EncoderTags.from_sk_tags",
    "كاتيجوري_وتيلس_ينكودينج_ريلاتيون": "category_encoders.utils.EncodingRelation",
    "كاتيجوري_وي_WOE_ينكودير": "category_encoders.woe.WOEEncoder",
    "كاتيجوري_وي_WOE_ينكودير_ضبط_ترانسفورم_ريكويست": "category_encoders.woe.WOEEncoder.set_transform_request",
}

CATEGORY_ENCODERS_CONSTS = {
    "كاتيجوري_وتيلس_أساس_ينكودير_ينفاريانك_ثريشولد": "category_encoders.utils.BaseEncoder.INVARIANCE_THRESHOLD",
    "كاتيجوري_وتيلس_ميسينج_سينتينيل": "category_encoders.utils.MISSING_SENTINEL",
    "كاتيجوري_وتيلس_ونكنون_سينتينيل": "category_encoders.utils.UNKNOWN_SENTINEL",
}

IMPORT_MODULES = ['category_encoders', 'category_encoders.backward_difference', 'category_encoders.base_contrast_encoder', 'category_encoders.basen', 'category_encoders.binary', 'category_encoders.cat_boost', 'category_encoders.count', 'category_encoders.count_target', 'category_encoders.glmm', 'category_encoders.gray', 'category_encoders.hashing', 'category_encoders.helmert', 'category_encoders.james_stein', 'category_encoders.leave_one_out', 'category_encoders.m_estimate', 'category_encoders.multi_hot', 'category_encoders.one_hot', 'category_encoders.ordinal', 'category_encoders.polynomial', 'category_encoders.quantile_encoder', 'category_encoders.rankhot', 'category_encoders.sum_coding', 'category_encoders.target_encoder', 'category_encoders.utils', 'category_encoders.woe', 'category_encoders.wrapper']
IMPORT_CHECK = r"(?<![\w.])(?:category_encoders)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CATEGORY_ENCODERS_HELP = [
    "# category_encoders - ترميز المتغيرات الفئوية",
]

_CATEGORY_ENCODERS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _category_encoders_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CATEGORY_ENCODERS_CONSTS:
        return CATEGORY_ENCODERS_CONSTS[word]
    if word in CATEGORY_ENCODERS_FUNCS:
        return CATEGORY_ENCODERS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CATEGORY_ENCODERS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CATEGORY_ENCODERS_TOKEN.sub(_category_encoders_replace, text)
