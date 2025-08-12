Name:           autocutsel
Version:        0.10.1
Release:        1%{?dist}
Summary:        Synchronize X11 cutbuffer and CLIPBOARD selection

License:        GPLv2+
URL:            https://github.com/domomg/autocutsel
Source0:        %{name}-%{version}.tar.gz

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  rpmdevtools
BuildRequires:  libXaw-devel
BuildRequires:  libX11-devel
BuildRequires:  libXtst-devel
BuildRequires:  pkgconfig

%description
Autocutsel keeps the X11 cutbuffer and the CLIPBOARD selection synchronized.
Useful when VNC clients sync the cutbuffer but not modern X selections.

%prep
%setup -q

%build
%configure
make %{?_smp_mflags}

%install
rm -rf %{buildroot}
make install DESTDIR=%{buildroot}

%files
%license COPYING
%doc README
%{_bindir}/autocutsel
%{_bindir}/cutsel

%changelog
- initial package via GitHub Actions
