%global tl_name transition-metals
%global tl_revision 79082

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.0
Release:	%{tl_revision}.1
Summary:	Hybridization diagrams for transition metal complexes
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/unicodetex/latex/transition-metals
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/transition-metals.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/transition-metals.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides tools for drawing hybridization diagrams for
transition-metal complexes. From a compact complex specification, it
automatically derives the d-electron count, spin state, magnetic
behaviour, effective atomic number, and the orbitals involved in
hybridization.

