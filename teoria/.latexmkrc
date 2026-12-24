# Custom .latexrc file

# Always create PDFs and set default engine to LuaLaTeX
# $pdf_mode = 4;

$pdf_mode = 1; # tex -> pdf

# Set the lualatex variable
#$lualatex = 'lualatex --file-line-error %O %S';

# Set the preview variables. The two options below are mutially
# exclusive!
# Preview after each build (equivalent to -pv on command line)
$preview_mode = 1;
# Preview continuously (equivalent to -pvc on command line)
#$preview_continuous_mode = 1;

# Comment to use the Preview.app
# $pdf_previewer = 'open -a Skim %S';
$pdf_previewer = 'open -a Skim';
# $pdf_previewer = 'zathura --synctex-forward %S';
#$pdf_previewer = 'open -a Zathura.app --synctex-forward %S';
#$pdf_previewer = 'zathura -x "vim --servername VIM --remote +%{line} %{input}" %O %S';

# Special latexmk makeindex line for .dtx files
$makeindex = "makeindex -s gind.ist %O -o %D %S";

#$pdflatex = 'lualatex -synctex=1 -interaction=nonstopmode --file-line-error %0 %S';
#
$pdflatex = 'lualatex -synctex=1 -interaction=nonstopmode --shell-escape %O %S';
#$pdflatex = 'pdflatex -synctex=1 -interaction=nonstopmode %O %S';
#@generated_exts = (@generated_exts, 'synctex.gz');

# Files to be cleaned.
$clean_ext = 'bbl rel %R-blx.bib %R.synctex.gz nav out snm vrb thm brf';
$clean_full_ext = 'bbl synctex pdfsync';

@{default_files} = 'svd.tex'
