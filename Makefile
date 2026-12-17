.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1190 demo
grafico:
	./bin/ara1190 grafico assets/grafico.svg
serve:
	./bin/ara1190 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1190 grafico /tmp/ara1190-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1190-grafico-check.svg
	./bin/ara1190 demo > /dev/null
	./bin/ara1190 relationships exemplo/relacoes.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
