.PHONY: build pdf txt check clean

build:
	python3 scripts/build.py

pdf: build
	pdflatex -interaction=nonstopmode resume.tex
	mv resume.pdf Devraj_Raisal_Resume.pdf

txt: build
	cat resume.txt

check: build
	python3 -m json.tool resume.json > /dev/null && echo "resume.json is valid JSON"

clean:
	rm -f *.aux *.log *.out *.fls *.fdb_latexmk ats-extract.txt
