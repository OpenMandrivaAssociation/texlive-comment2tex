%global tl_name comment2tex
%global tl_revision 79318

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.0
Release:	%{tl_revision}.1
Summary:	Include annotated source files as LaTeX listings
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/generic/comment2tex
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/comment2tex.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/comment2tex.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/comment2tex.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
BuildRequires:	texlive-tlpkg
%texlive_base_requires
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package typesets source files that keep their documentation in
special comments: doc-comment lines become ordinary LaTeX, everything
else becomes a listing. A Lua converter handles the transformation, and
two TeX wrappers, one for LaTeX/LuaLaTeX and one for plain TeX, provide
\includebash and \includelua to pull annotated Bash or Lua sources into
the document. Under LuaLaTeX the conversion runs in process; under
pdfLaTeX it uses shell escape or a separate pre-build run.

