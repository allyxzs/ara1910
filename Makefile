.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1910 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1910 demo
grafico:
	./bin/ara1910 grafico assets/grafico.svg
serve:
	./bin/ara1910 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1910 grafico /tmp/ara1910-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1910-grafico-check.svg
	./bin/ara1910 demo > /dev/null
	./bin/ara1910 dough exemplo/dough.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
