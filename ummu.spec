%define debug_package %{nil}
Summary: Implementation of UMMU library
Name: libummu
Version: 1.0.0
Release: 2
License: MIT
%global libummu_version 1
Group: Development/Libraries/C
URL: https://gitee.com/openeuler/ummu/
Source0: %{name}.tar.gz

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  make
ExclusiveArch:  aarch64

BuildRoot:      %{_tmppath}/%{name}

%description
Implementation of UMMU library

%package devel
Summary:  Implementation of UMMU library

%description devel
This package is required to manage permission table
for SVA scene.

%prep
%setup -q -n ummu

%build
mkdir -p build
cd build
cmake .. \
  -DCMAKE_INSTALL_PREFIX=/usr \
  -DCMAKE_INSTALL_LIBDIR=lib64 \
  -DCMAKE_BUILD_TYPE=Release 
make

%install
rm -rf %{buildroot}
mkdir -p %{buildroot}
cd build
#cmake --install . --prefix %{buildroot}/usr
make DESTDIR=%{buildroot} install
cd %{buildroot}%{_libdir}
cp -a libummu.so libummu.so.%{libummu_version}

ln -sf libummu.so.%{libummu_version} libummu.so

#%clean
#rm -rf $RPM_BUILD_ROOT

%preun
cd %{_libdir}
rm libummu.so

%files
%{_libdir}/libummu.so.%{libummu_version}
 
%files devel
%{_libdir}/libummu.so*
%{_includedir}/ummu_api.h
%{_includedir}/ummu_core.h

%changelog
* Sat Nov 15 2025 Liming An <anliming1@h-partners.com> - 1.0.0-2
- Remove the x86 support from the source code and specify the
  aarch64 in the spec.
  Change indent.

* Mon Nov 3 2025 jiangsihui <jiangsihui@huawei.com> - 1.0.0-1
- Supports permission table management functions, including
  the creation, release, and invalidation of permission tables,
  while also supporting context maintenance for operating
  permission tables.
