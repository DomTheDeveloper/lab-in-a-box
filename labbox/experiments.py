"""Six reproducible, original synthetic reference experiments.

These are teaching baselines and software demonstrations, not collected NU
student data, live LLM evaluations, or empirical evidence of effectiveness.
"""

from __future__ import annotations

from collections import Counter
import hashlib
import json
import math
import random
import re
import statistics

from .metrics import accuracy, classification_metrics, cohen_kappa, mean_reciprocal_rank, paired_summary, recall_at_k


PODS = [
    {"id": "llm-evaluation", "title": "Grounded answer evaluation",
     "question": "How do answer accuracy, abstention, and source support differ between two local QA baselines?",
     "description": "Evaluate scripted and extractive answers on a fictional campus knowledge base."},
    {"id": "retrieval", "title": "Evidence retrieval",
     "question": "How does BM25 compare with token overlap on a small, fully inspectable corpus?",
     "description": "Rank synthetic documents and evaluate relevance with MRR and recall@3."},
    {"id": "multimodal", "title": "Synthetic feature fusion",
     "question": "Does combining text with simulated visual measurements improve this synthetic classifier?",
     "description": "Fit nearest-centroid models on separate training data and compare held-out predictions."},
    {"id": "hci", "title": "Usability measurement",
     "question": "What do paired task-completion summaries reveal in a simulated interface comparison?",
     "description": "Analyze completion, errors, time, order, and paired changes from synthetic task logs."},
    {"id": "data-curation", "title": "Auditable data curation",
     "question": "Which quality defects are removed by explicit, logged validation rules?",
     "description": "Validate, normalize, and deduplicate a synthetic sensor table with a complete audit trail."},
    {"id": "engagement", "title": "Virtual research engagement",
     "question": "How can a small cohort report participation and paired surveys without overstating evidence?",
     "description": "Analyze a synthetic six-pod cohort, missing responses, activity, and reviewer agreement."},
]

_STOP = {"a", "an", "and", "are", "at", "be", "can", "do", "does", "for", "from", "how", "i",
         "in", "is", "it", "of", "on", "the", "to", "what", "when", "where", "which", "with"}
_ABSTAIN = "Not available in the supplied source."


def _tokens(text: str) -> list[str]:
    return [word for word in re.findall(r"[a-z0-9]+", text.lower()) if word not in _STOP]


def _mean(values):
    values = list(values)
    return statistics.mean(values) if values else None


def _digest(value) -> str:
    encoded = json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def _model(model_id: str, label: str, metrics: dict, predictions: list, **extra) -> dict:
    return {"id": model_id, "label": label,
            "metrics": {**metrics, "external_api_calls": 0, "api_cost_usd": 0.0},
            "predictions": predictions, **extra}


def _qa(seed: int) -> dict:
    rng = random.Random(seed)
    facts = [
        {"id": "F01", "topic": "library", "terms": ["open", "opens", "opening", "hours"], "answer": "08:30", "text": "The fictional Sequoia Campus library opens at 08:30 on weekdays."},
        {"id": "F02", "topic": "library", "terms": ["borrow", "loan", "loans", "books"], "answer": "14 days", "text": "The Sequoia Campus library lends ordinary books for 14 days."},
        {"id": "F03", "topic": "robotics", "terms": ["room", "meet", "meeting", "meets"], "answer": "Room 210", "text": "The fictional robotics club meets in Room 210."},
        {"id": "F04", "topic": "shuttle", "terms": ["depart", "departs", "frequency", "interval"], "answer": "20 minutes", "text": "The fictional campus shuttle departs every 20 minutes."},
        {"id": "F05", "topic": "tutoring", "terms": ["cost", "price", "fee", "pay"], "answer": "No charge", "text": "Peer tutoring at the fictional campus has no charge."},
        {"id": "F06", "topic": "helpdesk", "terms": ["close", "closes", "closing", "hours"], "answer": "18:00", "text": "The fictional campus helpdesk closes at 18:00 on weekdays."},
        {"id": "F07", "topic": "printer", "terms": ["color", "colour", "page", "cost"], "answer": "0.15 credits", "text": "One color printer page at the fictional campus costs 0.15 credits."},
        {"id": "F08", "topic": "makerspace", "terms": ["training", "orientation", "access", "required"], "answer": "Safety orientation", "text": "The fictional makerspace requires a safety orientation for access."},
    ]
    questions = [
        ("When does the library open?", "F01"), ("What are the library opening hours?", "F01"),
        ("How long can I borrow library books?", "F02"), ("What is the library loan period?", "F02"),
        ("Where does robotics meet?", "F03"), ("Which room is the robotics meeting in?", "F03"),
        ("How often does the shuttle depart?", "F04"), ("What is the shuttle frequency?", "F04"),
        ("What does tutoring cost?", "F05"), ("What is the tutoring fee?", "F05"),
        ("When does the helpdesk close?", "F06"), ("What are helpdesk hours?", "F06"),
        ("How much is a color printer page?", "F07"), ("What training is required for makerspace access?", "F08"),
        ("When can I first enter the book building?", "F01"),
        ("How long may a volume stay checked out?", "F02"),
        ("When does the library cafe close?", None), ("What is the robotics membership fee?", None),
        ("What is the shuttle ticket price?", None), ("Which holidays close the helpdesk?", None),
        ("Who leads the makerspace orientation?", None), ("What is tomorrow's weather?", None),
        ("What is the library late return fine?", None), ("How much is parking?", None),
    ]
    rng.shuffle(questions)
    by_id = {fact["id"]: fact for fact in facts}
    rows = [{"id": f"SYN-QA-{i:03}", "question": question,
             "gold_fact_id": gold, "expected_answer": by_id[gold]["answer"] if gold else _ABSTAIN}
            for i, (question, gold) in enumerate(questions, 1)]
    result_models = []
    for model_id, label in [("scripted", "Topic-only scripted baseline"), ("grounded", "Lexical extractive baseline")]:
        predictions = []
        for row in rows:
            tokens = set(_tokens(row["question"]))
            if model_id == "scripted":
                chosen = next((fact for fact in facts if fact["topic"] in tokens), None)
            else:
                candidates = [(len(tokens & set(fact["terms"])), fact) for fact in facts if fact["topic"] in tokens]
                candidates.sort(key=lambda item: (-item[0], item[1]["id"]))
                chosen = candidates[0][1] if candidates and candidates[0][0] >= 1 else None
            answer = chosen["answer"] if chosen else (_ABSTAIN if model_id == "grounded" else "Ask the campus office")
            predictions.append({"example_id": row["id"], "answer": answer,
                                "source_id": chosen["id"] if chosen and model_id == "grounded" else None,
                                "correct": answer == row["expected_answer"],
                                "answerable": row["gold_fact_id"] is not None,
                                "abstained": answer == _ABSTAIN})
        answerable = [item for item in predictions if item["answerable"]]
        unanswerable = [item for item in predictions if not item["answerable"]]
        answered = [item for item in predictions if not item["abstained"]]
        result_models.append(_model(model_id, label,
            {"accuracy": _mean(item["correct"] for item in predictions),
             "answerable_accuracy": _mean(item["correct"] for item in answerable),
             "abstention_recall": _mean(item["abstained"] for item in unanswerable),
             "incorrect_answer_rate": _mean(not item["correct"] for item in answered),
             "citation_coverage": _mean(item["source_id"] is not None for item in answered),
             "sample_count": len(rows)}, predictions))
    return {"sample_size": len(rows), "dataset": {"facts": facts, "questions": rows, "abstention_answer": _ABSTAIN},
            "models": result_models, "method": "Topic matching versus lexical, source-linked extraction; exact answer evaluation.",
            "limitations": ["No LLM, pretrained model, API, or generated natural-language model response is used.",
                            "These fictional questions are a transparent harness fixture, not a realistic language benchmark.",
                            "Lexical overlap can answer an unanswerable question incorrectly; a citation alone does not prove relevance.",
                            "Exact matching treats paraphrases as different answers. Review error categories before interpreting accuracy."]}


def _retrieval(seed: int) -> dict:
    rng = random.Random(seed)
    texts = [
        ("D01", "Library borrowing", "Library books have a fourteen day loan. Renew a library book using the lending portal."),
        ("D02", "Library access", "Library opening hours begin at eight thirty. Quiet study rooms can be reserved."),
        ("D03", "Makerspace entry", "Makerspace access requires safety orientation training. Reserve a supervised tool session."),
        ("D04", "Makerspace equipment", "Makerspace equipment includes a laser cutter and printer. Training occurs before equipment access."),
        ("D05", "Tutoring booking", "Peer tutoring is free. Reserve a tutoring appointment in the learning portal."),
        ("D06", "Writing support", "Writing tutors offer free feedback on project abstracts and posters. Book an appointment."),
        ("D07", "Shuttle timetable", "Campus shuttle service departs every twenty minutes. The shuttle stop is near the library."),
        ("D08", "Bus parking", "Visitors can park cars in the south lot. Bus connections require a separate transit ticket."),
        ("D09", "Research data", "Keep consent records separate from research data. Store participant identifiers in a restricted folder."),
        ("D10", "Public research artifacts", "Share synthetic data and reproducible code. Remove participant identifiers before a public release review."),
        ("D11", "Experiment logs", "Record experiment configuration, random seed, data hash and code version for reproducibility."),
        ("D12", "Compute accounting", "Record compute minutes and API token costs. Ask for budget approval before paid compute work."),
        ("D13", "Poster showcase", "A research poster explains the question, methods, results and limitations. Cite data and software."),
        ("D14", "Club calendar", "The robotics club meets in room two ten. The chess club meets in the study lounge."),
    ]
    docs = [{"id": doc_id, "title": title, "text": text + " " + "General campus information. " * rng.randrange(4)}
            for doc_id, title, text in texts]
    queries = [
        ("renew borrowed library books", ["D01"]), ("reserve quiet study rooms", ["D02"]),
        ("makerspace safety training before equipment access", ["D03", "D04"]),
        ("free tutoring appointment", ["D05", "D06"]), ("writing feedback on a poster abstract", ["D06"]),
        ("shuttle departures near library", ["D07"]), ("where visitors park cars", ["D08"]),
        ("restricted participant identifiers and consent", ["D09"]),
        ("public synthetic reproducible code release", ["D10"]),
        ("experiment seed data hash version", ["D11"]), ("budget approval API compute costs", ["D12"]),
        ("poster question methods limitations", ["D13"]), ("robotics meeting room", ["D14"]),
        ("protect participants when sharing research artifacts", ["D09", "D10"]),
    ]
    rng.shuffle(queries)
    rows = [{"id": f"SYN-RET-{i:03}", "query": query, "relevant_ids": ids} for i, (query, ids) in enumerate(queries, 1)]
    counts = {doc["id"]: Counter(_tokens(doc["title"] + " " + doc["text"])) for doc in docs}
    df = Counter(word for count in counts.values() for word in count)
    mean_length = statistics.mean(sum(count.values()) for count in counts.values())
    models = []
    for model_id, label in [("overlap", "Token-overlap baseline"), ("bm25", "BM25 baseline")]:
        predictions = []
        for row in rows:
            query = set(_tokens(row["query"]))
            scored = []
            for doc in docs:
                count = counts[doc["id"]]
                if model_id == "overlap":
                    score = float(len(query & set(count)))
                else:
                    score = 0.0
                    for word in sorted(query):
                        tf = count[word]
                        if tf:
                            idf = math.log(1.0 + (len(docs) - df[word] + 0.5) / (df[word] + 0.5))
                            score += idf * tf * 2.5 / (tf + 1.5 * (0.25 + 0.75 * sum(count.values()) / mean_length))
                scored.append((doc["id"], score))
            scored.sort(key=lambda pair: (-pair[1], pair[0]))
            predictions.append({"query_id": row["id"], "gold_document_ids": row["relevant_ids"],
                                "retrieved_document_ids": [doc_id for doc_id, _ in scored],
                                "scores": [round(score, 8) for _, score in scored]})
        rankings = [item["retrieved_document_ids"] for item in predictions]
        golds = [row["relevant_ids"] for row in rows]
        models.append(_model(model_id, label,
            {"mrr": mean_reciprocal_rank(rankings, golds), "recall_at_3": recall_at_k(rankings, golds, 3),
             "top1_accuracy": _mean(ranking[0] in gold for ranking, gold in zip(rankings, golds)),
             "query_count": len(rows), "document_count": len(docs)}, predictions))
    return {"sample_size": len(rows), "dataset": {"documents": docs, "queries": rows}, "models": models,
            "method": "Whitespace-independent tokenization, unique-token overlap, and BM25 (k1=1.5, b=0.75).",
            "limitations": ["Relevance labels and documents are hand-authored synthetic fixtures.",
                            "The small lexical corpus cannot establish performance on semantic or real university search.",
                            "Parameters are fixed in advance; no test-query tuning or pretrained embeddings are used."]}


def _multimodal(seed: int) -> dict:
    rng = random.Random(seed)
    words = {"woodland": ["trees", "leaves", "shade", "trail"], "waterfront": ["waves", "shore", "boat", "wet"],
             "townscape": ["road", "building", "traffic", "wall"]}
    centers = {"woodland": [0.72, 0.24, 0.40], "waterfront": [0.24, 0.72, 0.32], "townscape": [0.34, 0.35, 0.73]}
    labels = list(words)
    records = {}
    for split, per_class in [("train", 30), ("test", 15)]:
        rows = []
        for label in labels:
            for _ in range(per_class):
                text_label = label if rng.random() < 0.72 else rng.choice([x for x in labels if x != label])
                text = " ".join(rng.sample(words[text_label], 2) + ["scene"])
                features = [round(min(1.0, max(0.0, rng.gauss(mu, 0.24))), 5) for mu in centers[label]]
                rows.append({"id": f"SYN-MM-{split}-{len(rows) + 1:03}", "text": text,
                             "visual_features": features, "label": label})
        rng.shuffle(rows)
        records[split] = rows
    train, test = records["train"], records["test"]
    vocabulary = sorted({word for row in train for word in _tokens(row["text"])})
    means = [statistics.mean(row["visual_features"][i] for row in train) for i in range(3)]
    scales = [statistics.pstdev(row["visual_features"][i] for row in train) or 1.0 for i in range(3)]

    def features(row, mode):
        counts = Counter(_tokens(row["text"]))
        text = [counts[word] for word in vocabulary]
        norm = math.sqrt(sum(x * x for x in text)) or 1.0
        text = [x / norm for x in text]
        numeric = [(row["visual_features"][i] - means[i]) / scales[i] / math.sqrt(3) for i in range(3)]
        return text if mode == "text" else numeric if mode == "visual" else text + numeric

    models = []
    for mode, label in [("text", "Text-only nearest centroid"), ("visual", "Simulated visual nearest centroid"),
                        ("fusion", "Text + simulated visual fusion")]:
        centroids = {}
        for target in labels:
            vectors = [features(row, mode) for row in train if row["label"] == target]
            centroids[target] = [statistics.mean(column) for column in zip(*vectors)]
        predictions = []
        for row in test:
            vector = features(row, mode)
            distances = {target: sum((x - y) ** 2 for x, y in zip(vector, centroid)) for target, centroid in centroids.items()}
            prediction = min(distances, key=lambda target: (distances[target], target))
            predictions.append({"example_id": row["id"], "expected": row["label"], "predicted": prediction,
                                "correct": prediction == row["label"]})
        models.append(_model(mode, label,
            {**classification_metrics([item["expected"] for item in predictions], [item["predicted"] for item in predictions]),
             "training_count": len(train), "test_count": len(test)}, predictions,
            fitted_parameters={"training_ids": [row["id"] for row in train], "vocabulary": vocabulary,
                               "visual_means": means, "visual_scales": scales, "centroids": centroids}))
    return {"sample_size": len(test), "dataset": {**records, "feature_names": ["green_fraction", "blue_fraction", "edge_density"]},
            "models": models, "method": "Nearest-centroid supervised classification. Vocabulary and numeric scaling are fitted on training rows only.",
            "limitations": ["Visual features are generated numbers, not measurements from real images.",
                            "The data generator deliberately gives both modalities information; gains reflect its assumptions.",
                            "A single synthetic train/test split cannot establish generalization or real-world multimodal performance."]}


def _hci(seed: int) -> dict:
    rng = random.Random(seed)
    records = []
    for i in range(24):
        participant = f"SYN-HCI-{i + 1:03}"
        difficulty = rng.uniform(0.8, 1.3)
        guided_first = i % 2 == 0
        for condition in ["baseline", "guided"]:
            order = 1 if (condition == "guided") == guided_first else 2
            practice = 0.96 if order == 2 else 1.0
            base_time = 96 if condition == "baseline" else 78
            seconds = round(max(15, rng.gauss(base_time * difficulty * practice, 16)), 2)
            success = rng.random() < (0.75 if condition == "baseline" else 0.88)
            errors = max(0, int(round(rng.gauss(2.0 if condition == "baseline" else 0.9, 1.2))))
            records.append({"participant_id": participant, "condition": condition, "order": order,
                            "task_id": "synthetic-artifact-submission", "completion_seconds": seconds,
                            "completed": success, "errors": errors})
    models = []
    for condition, label in [("baseline", "Baseline interface"), ("guided", "Guided interface")]:
        rows = [row for row in records if row["condition"] == condition]
        models.append(_model(condition, label,
            {"completion_rate": _mean(row["completed"] for row in rows),
             "mean_seconds": _mean(row["completion_seconds"] for row in rows),
             "median_seconds": statistics.median(row["completion_seconds"] for row in rows),
             "mean_errors": _mean(row["errors"] for row in rows), "trial_count": len(rows)}, rows))
    baseline = [row["completion_seconds"] for row in records if row["condition"] == "baseline"]
    guided = [row["completion_seconds"] for row in records if row["condition"] == "guided"]
    return {"sample_size": 24, "dataset": {"trials": records,
            "simulation_parameters": {"baseline_success_probability": 0.75, "guided_success_probability": 0.88,
                                      "baseline_seconds_center": 96, "guided_seconds_center": 78}},
            "models": models, "paired_time_comparison": paired_summary(baseline, guided, seed=seed),
            "method": "Paired synthetic task trials, alternating order; summarize all trials including incomplete attempts.",
            "limitations": ["All 24 participant identifiers and task observations are simulated.",
                            "The generator assumes a guided-interface advantage. This is not evidence that an actual interface improves usability.",
                            "Completion time includes unsuccessful attempts; inspect completion rates alongside time.",
                            "The bootstrap interval demonstrates a calculation under independent simulated pairs, not a completed human-subject study."]}


def _valid_sensor(row):
    if not isinstance(row.get("sample_id"), str) or not re.fullmatch(r"SYN-SENSOR-\d{3}", row["sample_id"]):
        return False, "invalid_sample_id", None
    value = row.get("temperature_c")
    if isinstance(value, bool):
        return False, "invalid_temperature", None
    try:
        converted = float(value)
    except (ValueError, TypeError, OverflowError):
        return False, "missing_or_invalid_temperature", None
    if not math.isfinite(converted) or not -20 <= converted <= 60:
        return False, "temperature_out_of_range", None
    if row.get("category") not in {"warm", "cool"}:
        return False, "invalid_category", None
    return True, "valid", {"sample_id": row["sample_id"], "temperature_c": converted, "category": row["category"]}


def _curation(seed: int) -> dict:
    rng = random.Random(seed)
    raw = [{"sample_id": f"SYN-SENSOR-{i + 1:03}", "temperature_c": round(rng.uniform(8, 35), 2),
            "category": "warm" if i % 2 else "cool"} for i in range(60)]
    raw.extend(dict(raw[i]) for i in [0, 3, 10, 17, 25, 32])
    for i in [2, 8, 16]:
        raw[i]["temperature_c"] = None
    for i in [5, 22]:
        raw[i]["temperature_c"] = 500
    for i in [6, 19]:
        raw[i]["category"] = "unknown"
    for i in [7, 20, 31, 42]:
        raw[i]["temperature_c"] = str(raw[i]["temperature_c"])
    rng.shuffle(raw)
    cleaned, audit, seen = [], [], set()
    for index, row in enumerate(raw):
        valid, reason, normalized = _valid_sensor(row)
        if valid and row["sample_id"] in seen:
            valid, reason = False, "duplicate_sample_id"
        if valid:
            seen.add(row["sample_id"])
            cleaned.append(normalized)
            action = "normalize" if isinstance(row["temperature_c"], str) else "retain"
        else:
            action = "drop"
        audit.append({"source_row": index, "sample_id": row.get("sample_id"), "action": action, "reason": reason})

    def quality(rows):
        ids = [row.get("sample_id") for row in rows]
        cells = sum(row.get(field) is not None and row.get(field) != "" for row in rows for field in ["sample_id", "temperature_c", "category"])
        return {"row_count": len(rows), "valid_fraction": _mean(_valid_sensor(row)[0] for row in rows),
                "unique_fraction": len(set(ids)) / len(rows) if rows else None,
                "completeness": cells / (3 * len(rows)) if rows else None,
                "duplicate_count": len(rows) - len(set(ids)),
                "retention_fraction": len(rows) / len(raw)}

    return {"sample_size": len(raw), "dataset": {"raw_records": raw, "schema": {"temperature_c": "finite number in [-20,60]",
             "category": ["warm", "cool"], "sample_id": "SYN-SENSOR-NNN, unique after cleaning"}},
            "models": [_model("raw", "Raw synthetic records", quality(raw), raw),
                       _model("curated", "Validated and deduplicated records", quality(cleaned), cleaned)],
            "artifacts": {"cleaned_records": cleaned, "audit_log": audit, "rule_version": "1.0"},
            "method": "Validate IDs, normalize numeric strings, enforce bounds and category, then retain first valid row per ID; log every decision.",
            "limitations": ["Validity is defined by these explicit fixture rules, not by real-world sensor truth.",
                            "Deleting invalid rows may introduce selection bias in actual data; inspect attrition before analysis.",
                            "Deduplication retains the first valid occurrence; conflicting real duplicates require a domain policy.",
                            "Quality improvements do not demonstrate improved downstream model accuracy."]}


def _engagement(seed: int) -> dict:
    rng = random.Random(seed)
    participants, activity, ratings = [], [], []
    for i in range(24):
        pod = f"SYN-POD-{i // 4 + 1:02}"
        participant_id = f"SYN-ENG-{i + 1:03}"
        confidence = rng.randint(1, 4)
        belonging = rng.randint(2, 4)
        missing = i in {7, 19}
        participants.append({"participant_id": participant_id, "pod_id": pod,
            "confidence_pre": confidence, "confidence_post": None if missing else min(5, max(1, confidence + rng.choice([-1, 0, 1, 1, 2]))),
            "belonging_pre": belonging, "belonging_post": None if missing else min(5, max(1, belonging + rng.choice([-1, 0, 0, 1, 1]))),
            "data_kind": "synthetic"})
        for week in range(1, 9):
            contributions = rng.randint(0, 4) + (1 if week > 4 and rng.random() < 0.4 else 0)
            activity.append({"participant_id": participant_id, "pod_id": pod, "week": week,
                             "contributions": contributions, "peer_reviews": rng.randrange(3),
                             "meeting_attended": rng.random() < 0.76})
    for i in range(18):
        a = rng.randint(1, 4)
        b = max(1, min(4, a + rng.choice([-1, 0, 0, 0, 1])))
        ratings.append({"artifact_id": f"SYN-ARTIFACT-{i + 1:03}", "rater_a": a, "rater_b": b})
    complete = [row for row in participants if row["confidence_post"] is not None and row["belonging_post"] is not None]
    models = []
    for phase, week, label in [("pre", 1, "Baseline / week one"), ("post", 8, "Follow-up / week eight")]:
        events = [row for row in activity if row["week"] == week]
        predictions = [{"participant_id": row["participant_id"], "pod_id": row["pod_id"],
                        "confidence": row[f"confidence_{phase}"], "belonging": row[f"belonging_{phase}"]} for row in complete]
        models.append(_model(phase, label,
            {"confidence_mean": _mean(row["confidence"] for row in predictions),
             "belonging_mean": _mean(row["belonging"] for row in predictions),
             "active_participation_rate": _mean(row["contributions"] > 0 for row in events),
             "mean_contributions": _mean(row["contributions"] for row in events),
             "mean_peer_reviews": _mean(row["peer_reviews"] for row in events),
             "meeting_attendance_rate": _mean(row["meeting_attended"] for row in events),
             "paired_respondents": len(complete), "cohort_count": len(participants)}, predictions))
    pod_changes = []
    for pod_id in sorted({row["pod_id"] for row in complete}):
        group = [row for row in complete if row["pod_id"] == pod_id]
        pod_changes.append({"pod_id": pod_id, "paired_count": len(group),
                            "confidence_change": _mean(row["confidence_post"] - row["confidence_pre"] for row in group),
                            "belonging_change": _mean(row["belonging_post"] - row["belonging_pre"] for row in group)})
    return {"sample_size": len(participants), "dataset": {"participants": participants, "weekly_activity": activity, "artifact_ratings": ratings,
            "survey_scale": {"minimum": 1, "maximum": 5, "instrument_status": "unvalidated demonstration items"}},
            "models": models,
            "analysis": {"missing_post_count": len(participants) - len(complete),
                         "complete_case_count": len(complete), "pod_changes": pod_changes,
                         "mean_pod_confidence_change": _mean(row["confidence_change"] for row in pod_changes),
                         "mean_pod_belonging_change": _mean(row["belonging_change"] for row in pod_changes),
                         "rater_agreement": accuracy([row["rater_a"] for row in ratings], [row["rater_b"] for row in ratings]),
                         "rater_kappa": cohen_kappa([row["rater_a"] for row in ratings], [row["rater_b"] for row in ratings])},
            "method": "Complete-case descriptive surveys, all-cohort weekly activity, equal-weight pod changes, and two-reviewer agreement.",
            "limitations": ["All participants, activity, surveys, and ratings are synthetic; no student study has been conducted by this program.",
                            "Survey scores use unvalidated teaching items and are descriptive ordinal summaries.",
                            "Pre/post surveys use the same 22 complete pairs; activity uses the full cohort of 24. Missing post responses are not imputed.",
                            "Six pods provide feasibility information, not a powered efficacy trial. No student-level significance test or causal claim is made.",
                            "Unweighted kappa is a reference agreement measure; the demonstration's ordinal ratings may warrant a prespecified weighted measure in real research."]}


_RUNNERS = {"llm-evaluation": _qa, "retrieval": _retrieval, "multimodal": _multimodal,
            "hci": _hci, "data-curation": _curation, "engagement": _engagement}


def run_pod(pod_id: str, seed: int = 42) -> dict:
    """Return the full deterministic dataset, predictions, metrics and limits."""
    if pod_id not in _RUNNERS:
        raise ValueError(f"Unknown pod {pod_id!r}; choose one of {', '.join(_RUNNERS)}")
    if isinstance(seed, bool) or not isinstance(seed, int):
        raise ValueError("seed must be an integer")
    metadata = next(pod for pod in PODS if pod["id"] == pod_id)
    result = _RUNNERS[pod_id](seed)
    output = {"pod_id": pod_id, "title": metadata["title"], "question": metadata["question"],
              "data_kind": "synthetic", "seed": seed, "dataset_digest": _digest(result["dataset"]), **result}
    json.dumps(output, allow_nan=False)
    return output
