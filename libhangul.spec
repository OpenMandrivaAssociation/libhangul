%define major 1
%define libname %mklibname hangul %{major}
%define devname %mklibname -d hangul

Summary:	A generalized and portable library for hangul
Name:		libhangul
Version:	0.2.0
Release:	1
License:	LGPL-2.1-or-later
Group:		System/Internationalization
Url:		https://github.com/libhangul/libhangul
Source0:	https://github.com/libhangul/libhangul/archive/refs/tags/%{name}-%{version}.tar.gz
BuildRequires:  gettext-devel, automake, autoconf
BuildRequires:  slibtool, libtool-autoconf-macros
BuildRequires:  make


%description
libhangul is a generalized and portable library for processing hangul.

%files -f %{name}.lang
%{_bindir}/hangul
%{_datadir}/libhangul

#----------------------------------------------------------------------------

%package -n	%{libname}
Summary:	Main libhangul library
Group:		System/Internationalization

%description -n %{libname}
libhangul is a generalized and portable library for processing hangul.

%files -n %{libname}
%{_libdir}/libhangul.so.%{major}*

#----------------------------------------------------------------------------

%package -n	%{devname}
Summary:	Development files for %{name}
Group:		Development/C
Requires:	%{libname} = %{EVRD}

%description -n %{devname}
Headers of %{name} for development.

%files -n %{devname}
%doc AUTHORS COPYING ChangeLog NEWS README
%{_includedir}/hangul-1.0/hangul.h
%{_libdir}/*.so
%{_libdir}/pkgconfig/libhangul.pc

#----------------------------------------------------------------------------

%prep
%autosetup -n libhangul-%{name}-%{version}
touch ChangeLog

%build
export LIBTOOLIZE=slibtoolize
autoreconf -fi
%configure
%make

%install
%makeinstall_std

%find_lang %{name}
