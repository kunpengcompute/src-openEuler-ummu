Summary: Implementation of UMMU library
Name: libummu
Version: 1.0.3
Release: 2
License: MIT
%global abi_version  1
Group: Development/Libraries/C
URL: https://atomgit.com/openeuler/libummu
Source0: %{name}-%{version}.tar.gz
Patch1: 0001-UMMU-DK-Adjust-PLB-Refresh-Timing-in-grant.patch
Patch2: 0002-UMMU-DK-Fix-log-level-initialization-issue.patch
Patch3: 0003-UMMU-DK-Widen-userspace-lock-scope-to-prevent-deadlo.patch
Patch4: 0004-UMMU-DK-Fixing-the-lock-usage-problem.patch

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  make
ExclusiveArch:  aarch64

BuildRoot:      %{_tmppath}/%{name}

%description
Implementation of UMMU library

%package devel
Summary:  Implementation of UMMU library
Requires: %{name}%{?_isa} = %{version}-%{release}

%description devel
This package is required to manage permission table
for SVA scene.

%prep
%autosetup -n %{name}-%{version} -p1

%build
mkdir -p build
cd build
cmake .. \
  -DCMAKE_INSTALL_PREFIX=/usr \
  -DCMAKE_INSTALL_LIBDIR=lib64 \
  -DCMAKE_C_FLAGS="%{optflags}" \
  -DCMAKE_CXX_FLAGS="%{optflags}" \
  -DPROJECT_VERSION=%{version} \
  -DLIB_SOVERSION=%{abi_version}

make

%install
rm -rf %{buildroot}
mkdir -p %{buildroot}
mkdir -p %{buildroot}%{_docdir}/ub/%{name}/
mkdir -p %{buildroot}%{_mandir}/man3/
cp -a doc/* %{buildroot}%{_docdir}/ub/%{name}/
install -m 644 README.md %{buildroot}%{_docdir}/ub/%{name}/
install -m 644 doc/man3/libummu.3 %{buildroot}%{_mandir}/man3/libummu.3
gzip -f9n %{buildroot}%{_mandir}/man3/libummu.3

cd build
#cmake --install . --prefix %{buildroot}/usr
make DESTDIR=%{buildroot} install
cd %{buildroot}%{_libdir}

#%clean
#rm -rf $RPM_BUILD_ROOT

%preun
cd %{_libdir}

%files
%{_libdir}/libummu.so.*
 
%files devel
%{_libdir}/libummu.so
%{_includedir}/ummu_api.h
%{_includedir}/ummu_core.h
%doc %{_docdir}/ub/%{name}/*
%{_mandir}/man3/libummu.3.gz

%changelog
* Tue May 19 2026 Liming An <anliming1@h-partners.com> - 1.0.3-2
- Change source package name and spec file name.

* Tue Apr 7 2026 Liming An <anliming1@h-partners.com> - 1.0.3-1
- Fixing the lock usage problem

* Tue Mar 17 2026 Liming An <anliming1@h-partners.com> - 1.0.2-1
- Adjust PLB Refresh Timing in grant
  Fix log level initialization issue.
  Synchronized the changes in the kernel header file ummu_core.h.
  The README file is adapted to the code repository address change.
  Widen userspace lock scope to prevent deadlock with kernfs.

* Wed Dec 3 2025 Liming An <anliming1@h-partners.com> - 1.0.1-0
- Add UMMU library doc and readme.
  Delete unused readme files.
  Modify cmake version from cmakelist.
  Modify build add debuginfo

* Sat Nov 15 2025 Liming An <anliming1@h-partners.com> - 1.0.0-2
- Remove the x86 support from the source code and specify the
  aarch64 in the spec.
  Change indent.

* Mon Nov 3 2025 jiangsihui <jiangsihui@huawei.com> - 1.0.0-1
- Supports permission table management functions, including
  the creation, release, and invalidation of permission tables,
  while also supporting context maintenance for operating
  permission tables.
