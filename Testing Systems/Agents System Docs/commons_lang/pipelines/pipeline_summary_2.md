# Documentation Pipeline Summary

## Configuration
- **Repository:** D:\VSOpenCode\C2D_skills\java-doc-test\commons-lang
- **Max Iterations:** 5
- **Standard Thresholds:** MD_to_Code >= 0.65 AND F_Quality >= 0.65
- **Additional Exit Condition:** Code_to_MD >= 0.65
- **DUS Threshold:** final_dus_score >= 0.7
- **Composite Formula:** (5/3) * (MD_to_Code + Code_to_MD + DUS)

## Execution Results

### Iteration Comparison

| Iteration | F_Quality | MD_to_Code | Code_to_MD | DUS Score | Composite | Status |
|-----------|-----------|------------|------------|-----------|-----------|--------|
| 1 | 0.9992316680806108 | 0.9988 | 1.0 | 0.5430156553984797 | 4.2363594256641335 | Not Best |
| 2 | 0.9911691508789645 | 0.98627 | 1.0 | 0.4860278303060609 | 4.120496383843435 | Not Best |
| 3 | 1.0 | 1.0 | 1.0 | 0.7879393276373142 | 4.646565546062191 | Best |
| 4 | — | — | — | — | — | Skipped |
| 5 | — | — | — | — | — | Skipped |

### Final Selection
- **Selected Iteration:** 3
- **Final Composite Score:** 4.646565546062191
- **Thresholds Met:** Yes
- **Reason:** All thresholds achieved

Выбрана третья версия: она имеет максимальную составную оценку среди проверенных документов. Все оценки получены независимыми md-verifier, DUS — их дочерними evaluate-dus; composite рассчитан вызовом поставляемой функции metrics.calculate_composite_score. Composite не нормирован к диапазону 0–1.

### Generated Files

Все относительные пути ниже разрешаются от `D:\VSOpenCode\C2D_skills\java-doc-test\commons-lang`.

| File | Path |
|------|------|
| Final Document | `.opencode/generated_document.md` |
| Iteration 1 Document | `.opencode/tmp/generated_document_iteration_1.md` |
| Iteration 1 Report | `.opencode/tmp/quality_report_iteration_1.md` |
| Iteration 2 Document | `.opencode/tmp/generated_document_iteration_2.md` |
| Iteration 2 Report | `.opencode/tmp/quality_report_iteration_2.md` |
| Iteration 3 Document | `.opencode/tmp/generated_document_iteration_3.md` |
| Iteration 3 Report | `.opencode/tmp/quality_report_iteration_3.md` |
| Iteration 1 DUS | `.opencode/tmp/dus_result_iteration_1.json` |
| Iteration 2 DUS | `.opencode/tmp/dus_result_iteration_2.json` |
| Iteration 3 DUS | `.opencode/tmp/dus_result_iteration_3.json` |
| Pipeline Summary | `.opencode/pipeline_summary.md` |
| Doc Structure | `.opencode/tmp/documentation_structure.json` |
| Package Set | `.opencode/tmp/code_blocks.json` |

Итерации 4 и 5 не выполнялись; соответствующие документы и отчеты не создавались. Дополнительные справочные материалы и свидетельства проверки находятся внутри `.opencode/`.

## Quality Progression

В первой итерации подтвержденность MD-to-Code составила 0.9988, F_Quality — 0.9992316680806108, но DUS 0.5430156553984797 не достиг порога. Во второй версии объемный справочник был переработан, однако выявлены неработающие относительные ссылки и неточные описания: MD-to-Code снизилась до 0.98627, F_Quality до 0.9911691508789645, DUS до 0.4860278303060609.

После исправления ссылок, описаний и проверки примеров третья версия получила MD-to-Code и F_Quality 1.0, DUS 0.7879393276373142. Полнота Code-to-MD во всех трех проверках составила 1.0 в пределах пакетной методики.

## Ошибки и восстановление

Первая попытка проверки итерации 3 в сессии `ses_d9c15ce42ffeHbYwdZuRyRp5R4` завершилась ошибкой провайдера `Country, region, or territory not supported`; итоговый отчет и DUS этой попыткой не были сохранены. После явного запроса пользователя проверка возобновлена свежим md-verifier `ses_d9c00f752ffeT1f7LzlcbWKQ4G` по уже сохраненному документу, без перегенерации. Повторная проверка успешно сохранила отчет и DUS. В таблице приведены ее реальные результаты, а не нули или оценки предыдущих версий. DUS fallback не применялся.

## Существенные ограничения

- Единицы стандартных метрик не являются доказательством безошибочности, безопасности, производительности или полного тестового покрытия.
- Полнота измеряется по 18 пакетам и 229 извлеченным top-level публичным типам. Поставляемый Java extractor не извлек методы внутри классов; покрытие каждого метода, внутренних типов и аннотаций не доказано.
- Семантические verdicts — экспертная проверка исходников/Javadoc; повторяющаяся навигация и шаблонные фразы могут повышать агрегатную оценку.
- Проверяющий повторил компиляцию с `--release 8` на доступном JDK и запуск 18 примеров с `-ea`. Это не полноценный Maven test suite, не CI-матрица и не запуск на Java 8 runtime.
- Maven, JMH, полный набор тестов проекта и рендеринг PlantUML не запускались.
- Абсолютные `file:`-ссылки привязаны к текущей машине; разрешения Markdown-просмотрщика и переносимость не гарантированы. Свежий сетевой запрос к Apache при финальной проверке не выполнялся: происхождение проверялось по сохраненному upstream tree и Git blob SHA.
- Связанные справочные страницы не оценивались как отдельные документы и не прошли формальную проверку всех Javadoc-контрактов.
- Остались редакционные рекомендации: конкретизировать 108 однословных заголовков, сократить повторы и перегруженные разделы.

Подробные основания и ограничения находятся в `D:\VSOpenCode\C2D_skills\java-doc-test\commons-lang\.opencode\tmp\quality_report_iteration_3.md`.
