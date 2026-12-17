.PHONY: build test demo grafico serve assets check clean
build:
	python3 -m compileall -q src bin/ara1130
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1130 demo
grafico:
	./bin/ara1130 grafico assets/grafico.svg
serve:
	./bin/ara1130 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1130 grafico /tmp/ara1130-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1130-grafico-check.svg
	./bin/ara1130 demo > /dev/null
	./bin/ara1130 postura exemplo/registros.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
