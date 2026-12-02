.PHONY: demo test validate serve export check

demo:
	python -m labbox demo --workspace workspace --seed 42

test:
	python -m unittest discover -s tests -v

validate:
	python -m labbox validate --workspace workspace

serve:
	python -m labbox serve --workspace workspace

export:
	python -m labbox export --workspace workspace --output site/data.json

check: test demo validate
	python tools/check_repository.py
