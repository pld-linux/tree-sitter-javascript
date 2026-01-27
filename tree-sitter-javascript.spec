#
# Conditional build:
%bcond_without	python3	# Python 3.x binding
%bcond_without	tests	# Python binding load test

Summary:	JavaScript grammar for tree-sitter
Summary(pl.UTF-8):	Gramatyka języka JavaScript dla tree-sittera
Name:		tree-sitter-javascript
Version:	0.25.0
Release:	1
License:	MIT
Group:		Libraries
#Source0Download: https://github.com/tree-sitter/tree-sitter-javascript/releases
Source0:	https://github.com/tree-sitter/tree-sitter-javascript/archive/v%{version}/%{name}-%{version}.tar.gz
# Source0-md5:	0479bd4f384ae013110a0d2689175032
URL:		https://github.com/tree-sitter/tree-sitter-javascript
# c11
BuildRequires:	gcc >= 6:4.7
%if %{with python3}
BuildRequires:	python3-devel >= 1:3.10
BuildRequires:	python3-setuptools >= 1:62.4.0
BuildRequires:	python3-wheel
%if %{with tests}
BuildRequires:	python3-tree-sitter >= 0.24
%endif
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 1.714
%endif
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%define		soname_ver	15.0

%description
JavaScript grammar for tree-sitter.

%description -l pl.UTF-8
Gramatyka języka JavaScript dla tree-sittera.

%package devel
Summary:	Header files for tree-sitter-javascript
Summary(pl.UTF-8):	Pliki nagłówkowe biblioteki tree-sitter-javascript
Group:		Development/Libraries
Requires:	%{name}%{?_isa} = %{version}-%{release}

%description devel
Header files for tree-sitter-javascript.

%description devel -l pl.UTF-8
Pliki nagłówkowe biblioteki tree-sitter-javascript.

%package static
Summary:	Static tree-sitter-javascript library
Summary(pl.UTF-8):	Statyczna biblioteka tree-sitter-javascript
Group:		Development/Libraries
Requires:	%{name}-devel%{?_isa} = %{version}-%{release}

%description static
Static tree-sitter-javascript library.

%description static -l pl.UTF-8
Statyczna biblioteka tree-sitter-javascript.

%package -n neovim-parser-javascript
Summary:	JavaScript parser for Neovim
Summary(pl.UTF-8):	Analizator składni języka JavaScript dla Neovima
Group:		Applications/Editors
Requires:	%{name}%{?_isa} = %{version}-%{release}

%description -n neovim-parser-javascript
JavaScript parser for Neovim.

%description -n neovim-parser-javascript -l pl.UTF-8
Analizator składni języka JavaScript dla Neovima.

%package -n python3-tree-sitter-javascript
Summary:	JavaScript parser for Python
Summary(pl.UTF-8):	Analizator składni języka JavaScript dla Pythona
Group:		Libraries/Python
Requires:	python3-tree-sitter >= 0.24

%description -n python3-tree-sitter-javascript
JavaScript parser for Python.

%description -n python3-tree-sitter-javascript -l pl.UTF-8
Analizator składni języka JavaScript dla Pythona.

%prep
%setup -q

%build
%{__make} \
	PREFIX="%{_prefix}" \
	INCLUDEDIR="%{_includedir}" \
	LIBDIR="%{_libdir}" \
	PCLIBDIR="%{_pkgconfigdir}" \
	CC="%{__cc}" \
	CFLAGS="%{rpmcppflags} %{rpmcflags}" \
	LDFLAGS="%{rpmldflags}"

%if %{with python3}
%py3_build

%if %{with tests}
PYTHONPATH=$(readlink -f build-3/lib.*) \
%{__python3} -m unittest discover -s bindings/python/tests
%endif
%endif

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT%{_libdir}/nvim/parser

%{__make} install \
	DESTDIR=$RPM_BUILD_ROOT \
	PREFIX="%{_prefix}" \
	INCLUDEDIR="%{_includedir}" \
	LIBDIR="%{_libdir}" \
	PCLIBDIR="%{_pkgconfigdir}"

%{__ln_s} -f libtree-sitter-javascript.so.%{soname_ver} $RPM_BUILD_ROOT%{_libdir}/libtree-sitter-javascript.so

%{__ln_s} ../../libtree-sitter-javascript.so.%{soname_ver} $RPM_BUILD_ROOT%{_libdir}/nvim/parser/javascript.so

# redundant symlink
%{__rm} $RPM_BUILD_ROOT%{_libdir}/libtree-sitter-javascript.so.15

%if %{with python3}
%py3_install

%{__rm} $RPM_BUILD_ROOT%{py3_sitedir}/tree_sitter_javascript/*.c
%endif

%clean
rm -rf $RPM_BUILD_ROOT

%post   -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%defattr(644,root,root,755)
%doc LICENSE README.md
%{_libdir}/libtree-sitter-javascript.so.%{soname_ver}
# XXX: who should own top dirs?
%dir %{_datadir}/tree-sitter
%dir %{_datadir}/tree-sitter/queries
%{_datadir}/tree-sitter/queries/javascript

%files devel
%defattr(644,root,root,755)
%{_libdir}/libtree-sitter-javascript.so
%{_includedir}/tree_sitter/tree-sitter-javascript.h
%{_pkgconfigdir}/tree-sitter-javascript.pc

%files static
%defattr(644,root,root,755)
%{_libdir}/libtree-sitter-javascript.a

%files -n neovim-parser-javascript
%defattr(644,root,root,755)
%{_libdir}/nvim/parser/javascript.so

%if %{with python3}
%files -n python3-tree-sitter-javascript
%defattr(644,root,root,755)
%dir %{py3_sitedir}/tree_sitter_javascript
%{py3_sitedir}/tree_sitter_javascript/_binding.abi3.so
%{py3_sitedir}/tree_sitter_javascript/__init__.py
%{py3_sitedir}/tree_sitter_javascript/__init__.pyi
%{py3_sitedir}/tree_sitter_javascript/py.typed
%{py3_sitedir}/tree_sitter_javascript/__pycache__
%{py3_sitedir}/tree_sitter_javascript/queries
%{py3_sitedir}/tree_sitter_javascript-%{version}-py*.egg-info
%endif
