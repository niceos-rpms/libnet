Summary:        C library for cross-platform network packet construction and injection
Summary(ru):    Библиотека C для кроссплатформенной генерации и инъекции сетевых пакетов
Name:           libnet
Version:        1.3
Release:        1%{?dist}
License:        BSD-2-Clause AND BSD-3-Clause
URL:            https://github.com/libnet/libnet
Source0:        https://github.com/libnet/libnet/releases/download/v%{version}/%{name}-%{version}.tar.gz
Patch0:         https://src.fedoraproject.org/rpms/libnet/raw/rawhide/f/libnet-config.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  %{_bindir}/pod2man

%description
Libnet is an API for building and manipulating network packets. It provides a
portable framework for low-level packet construction and injection. When used
together with libpcap, it can be used to implement analyzers, testers, and other
tools for working with network protocols. Libnet supports packet generation at both
the IP layer and the link layer and includes many helper routines.

%description -l ru
Libnet — это API для создания и обработки сетевых пакетов. Библиотека предоставляет
переносимый каркас для низкоуровневой работы с сетевыми пакетами, включая их генерацию
и отправку. В сочетании с libpcap позволяет реализовывать анализаторы, тестеры и другие
инструменты для работы с сетевыми протоколами. Libnet поддерживает создание пакетов как
на уровне IP, так и на канальном уровне и содержит множество вспомогательных функций.

%package        devel
Summary:        Development files for the libnet library
Summary(ru):    Файлы разработки для библиотеки libnet
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       pkgconfig

%description -n %{name}-devel
The %{name}-devel package contains headers, linker files, pkg-config metadata, and
development utilities needed to build software that uses libnet.

%description -l ru -n %{name}-devel
Пакет %{name}-devel включает заголовочные файлы и файлы для линковки, необходимые для
разработки программ, использующих libnet. Libnet особенно полезна при создании сетевых
утилит и тестового кода. См. man-страницы и примеры кода для получения подробной
информации.

%if 0%{!?_without_doc:1}
%package        doc
Summary:        Documentation for the libnet library
Summary(ru):    Документация для библиотеки libnet
BuildArch:      noarch
BuildRequires:  doxygen
BuildRequires:  graphviz

%description -n %{name}-doc
This subpackage contains generated API documentation and examples for libnet.

%description -l ru -n %{name}-doc
Документация для библиотеки libnet. Содержит описание API и примеры использования при
разработке приложений, которые работают с низкоуровневыми сетевыми пакетами.
%endif

%prep
%setup -q
%patch -P 0 -p1

# RU: Избегаем изменения soname библиотеки (см. https://github.com/libnet/libnet/issues/115).
# EN: Avoid changing the library SONAME (see https://github.com/libnet/libnet/issues/115).
sed -e 's/-version-info 9:0:0/-version-info 9:0:8/' -i src/Makefile.{am,in}

%build
%configure
%make_build

%install
%make_install INSTALL='install -p'

# RU: Не устанавливаем libtool .la и статическую библиотеку.
# EN: Do not ship libtool .la files and the static library.
rm -f %{buildroot}%{_libdir}/%{name}.{a,la}

# RU: Чистим docdir (будет использован подпакетом документации).
# EN: Clean docdir (it will be used by the documentation subpackage).
rm -rf %{buildroot}%{_defaultdocdir}

# RU: Подготавливаем примеры для использования в документации.
# EN: Prepare samples for use in documentation.
rm -rf sample/{Makefile*,win32}
for file in sample/*.[hc]; do
  sed \
    -e 's@#include "../include/libnet.h"@#include <libnet.h>@' \
    -e 's@#include "../include/config.h"@#include <config.h>@' \
    "$file" > "$file".new
    touch -c -r "$file" "$file".new
    mv -f "$file".new "$file"
done

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%license LICENSE
%doc README.md ChangeLog.md
%{_libdir}/%{name}.so.*

%files devel
%doc doc/MIGRATION.md doc/RAWSOCKET.md sample/
%{_bindir}/%{name}-config
%{_libdir}/%{name}.so
%{_libdir}/pkgconfig/%{name}.pc
%{_includedir}/%{name}.h
%{_includedir}/%{name}/
%{_mandir}/man1/%{name}*.1*
%{_mandir}/man3/%{name}*.3*

%if 0%{!?_without_doc:1}
%files doc
%doc doc/html/
%endif

%changelog
* Mon Jan 12 2026 NiceOS Team <niceos@ncsgp.ru> - 1.3-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
