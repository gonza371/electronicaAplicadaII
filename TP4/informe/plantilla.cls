\NeedsTeXFormat{LaTeX2e}

\LoadClass[journal, a4paper, 10pt]{IEEEtran}

\RequirePackage[utf8]{inputenc}
\RequirePackage[main=spanish]{babel}
\RequirePackage{mathptmx}
\RequirePackage{graphicx}
\RequirePackage{amsmath, amsfonts}
\RequirePackage{xfrac}
\RequirePackage{float}
\RequirePackage{enumitem}
\RequirePackage{booktabs}
\RequirePackage{tikz}
\RequirePackage{pgfplots}
\RequirePackage{circuitikz}
\RequirePackage{hyperref}
\RequirePackage{cuted}
\RequirePackage{caption}
\RequirePackage[table]{xcolor}
\usepackage{tabularx}
\usetikzlibrary{plotmarks}
\captionsetup{font=footnotesize, justification=centering, labelsep=period}
\pgfplotsset{compat=1.18}

% Paquete adicional para notas pendientes y reservas de figuras
\usepackage[colorinlistoftodos, textsize=scriptsize]{todonotes}

\renewcommand{\title}[1]{\gdef\@title{\fontsize{24}{28}\selectfont\bfseries #1}}

\hypersetup{
    colorlinks,
    citecolor=black,
    filecolor=black,
    linkcolor=black,
    urlcolor=black
}

\makeatletter

\newcommand{\materia}[1]{\def\@materia{#1}}
\newcommand{\comision}[1]{\def\@comision{#1}}
\newcommand{\titulo}[1]{
  \title{
    \vspace{1.5cm}
    \fontsize{24}{28}\selectfont\bfseries #1
  }
}
\newcommand{\autores}[1]{
  \author{
    \vspace{0.25cm}
    
    \fontsize{11}{13}\selectfont\bfseries\itshape #1 \\[0.3cm]
    
    \fontsize{10}{12}\selectfont
    \@materia\, 4R2,
    Ingeniería Electrónica, Facultad Regional Córdoba \\
    Universidad Tecnológica Nacional
  }
}

\makeatother

\newcommand{\ohm}{\ensuremath{\,\Omega}}
\newcommand{\kohm}{\ensuremath{\,\mathrm{k}\Omega}}
\newcommand{\Mohm}{\ensuremath{\,\mathrm{M}\Omega}}
\newcommand{\nF}{\ensuremath{\,\mathrm{nF}}}
\newcommand{\uF}{\ensuremath{\,\mathrm{\mu F}}}
\newcommand{\mF}{\ensuremath{\,\mathrm{mF}}}
\newcommand{\F}{\ensuremath{\,\mathrm{F}}}
\newcommand{\uV}{\ensuremath{\,\mathrm{\mu V}}}
\newcommand{\mV}{\ensuremath{\,\mathrm{mV}}}
\newcommand{\V}{\ensuremath{\,\mathrm{V}}}
\newcommand{\kV}{\ensuremath{\,\mathrm{kV}}}
\newcommand{\uA}{\ensuremath{\,\mathrm{\mu A}}}
\newcommand{\mA}{\ensuremath{\,\mathrm{mA}}}
\newcommand{\A}{\ensuremath{\,\mathrm{A}}}
\newcommand{\mH}{\ensuremath{\,\mathrm{mH}}}
\newcommand{\uH}{\ensuremath{\,\mathrm{\mu H}}}
\newcommand{\nH}{\ensuremath{\,\mathrm{nH}}}
\newcommand{\Hz}{\ensuremath{\,\mathrm{Hz}}}
\newcommand{\W}{\ensuremath{\,\mathrm{W}}}
\newcommand{\mW}{\ensuremath{\,\mathrm{mW}}}
\newcommand{\kW}{\ensuremath{\,\mathrm{kW}}}
\newcommand{\J}{\ensuremath{\,\mathrm{J}}}
\newcommand{\mJ}{\ensuremath{\,\mathrm{mJ}}}
\newcommand{\kJ}{\ensuremath{\,\mathrm{kJ}}}
\newcommand{\Wh}{\ensuremath{\,\mathrm{Wh}}}
\newcommand{\kWh}{\ensuremath{\,\mathrm{kWh}}}
\newcommand{\Celsius}{\ensuremath{\,^\circ\mathrm{C}}}
\newcommand{\Kelvin}{\ensuremath{\,\mathrm{K}}}
\newcommand{\s}{\ensuremath{\,\mathrm{s}}}
\newcommand{\ms}{\ensuremath{\,\mathrm{ms}}}
\newcommand{\us}{\ensuremath{\,\mathrm{\mu s}}}
\newcommand{\ns}{\ensuremath{\,\mathrm{ns}}}
\newcommand{\percent}{\ensuremath{\,\%}}


\endinput
