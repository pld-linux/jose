#
# Conditional build:
%bcond_with	tests		# run tests
#
Summary:	Tools for JSON Object Signing and Encryption (JOSE)
Name:		jose
Version:	15
Release:	1
License:	Apache v2.0
Group:		Applications
Source0:	https://github.com/latchset/jose/releases/download/v%{version}/%{name}-%{version}.tar.xz
# Source0-md5:	2c450792b447a1bb910523a725c740d7
URL:		https://github.com/latchset/jose
BuildRequires:	asciidoc
BuildRequires:	gcc
BuildRequires:	jansson-devel >= 2.10
BuildRequires:	meson
BuildRequires:	ninja
BuildRequires:	openssl-devel
BuildRequires:	pkgconfig
BuildRequires:	zlib-devel
Requires:	%{name}-libs%{?_isa} = %{version}-%{release}

%description
José is a command line utility for performing various tasks on JSON
Object Signing and Encryption (JOSE) objects. José provides a full
crypto stack including key generation, signing and encryption.

%package libs
Summary:	Library implementing JSON Object Signing and Encryption
Group:		Libraries
Conflicts:	jansson < 2.10

%description libs
This package contains a C library for performing JOSE operations.

%package devel
Summary:	Development files for lib%{name}
Group:		Development/Libraries
Requires:	%{name}-libs%{?_isa} = %{version}-%{release}
Requires:	jansson-devel
Requires:	pkgconfig

%description devel
This package contains development files for jose.

%prep
%setup -q

%if %{with tests}
# tests rely on no brace expansion of unquoted variables, which mksh (/bin/sh) does
%{__sed} -i -e '1s,^#!/bin/sh,#!/bin/bash,' tests/jose-*
%endif

%build
%meson
%meson_build

%{?with_tests:%meson_test}

%install
rm -rf $RPM_BUILD_ROOT
%meson_install

%{__rm} -r $RPM_BUILD_ROOT%{_datadir}/licenses

%clean
rm -rf $RPM_BUILD_ROOT

%post	libs -p /sbin/ldconfig
%postun	libs -p /sbin/ldconfig

%files
%defattr(644,root,root,755)
%doc COPYING
%attr(755,root,root) %{_bindir}/%{name}
%{_mandir}/man1/jose*.1*

%files libs
%defattr(644,root,root,755)
%{_libdir}/libjose.so.*.*.*
%ghost %{_libdir}/libjose.so.0

%files devel
%defattr(644,root,root,755)
%dir %{_includedir}/%{name}
%{_includedir}/%{name}/*.h
%{_libdir}/libjose.so
%{_pkgconfigdir}/%{name}.pc
%{_mandir}/man3/jose*.3*
