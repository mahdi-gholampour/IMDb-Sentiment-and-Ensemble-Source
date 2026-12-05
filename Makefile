.PHONY: verify
verify:
	python -m unittest discover -s src -p 'test_*.py' -v
