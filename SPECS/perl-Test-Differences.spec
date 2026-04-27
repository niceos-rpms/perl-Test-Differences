Name:           perl-Test-Differences
Version:        0.7200
Release:        1%{?dist}
Summary:        Show differences in tests (diff)
Summary(ru):    Показ различий в тестах (diff)

License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Test-Differences
Source0:        https://cpan.metacpan.org/modules/by-module/Test/Test-Differences-0.72.tar.gz

# RU: Мета-информация НАЙС.ОС (обязательные поля).
# EN: NiceOS metadata (mandatory fields).
Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

# RU: Опциональная тестовая зависимость Unknown::Values будет добавлена, когда появится в репозитории.
# EN: Optional test dependency Unknown::Values will be added once it is available in the repository.
# TODO: BuildRequires:  perl(Unknown::Values)

BuildRequires:  coreutils
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(B::Deparse)
BuildRequires:  perl(Capture::Tiny) >= 0.24
BuildRequires:  perl(Carp)
BuildRequires:  perl(Data::Dumper) >= 2.126
BuildRequires:  perl(Exporter)
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.76
BuildRequires:  perl(lib)
BuildRequires:  perl(Pod::Coverage) >= 0.18
BuildRequires:  perl(strict)
BuildRequires:  perl(Test::Builder)
BuildRequires:  perl(Test::More) >= 0.88
BuildRequires:  perl(Test::Pod) >= 1.22
BuildRequires:  perl(Test::Pod::Coverage) >= 1.08
BuildRequires:  perl(Text::Diff) >= 1.43
BuildRequires:  perl(warnings)

Requires:       perl(B::Deparse)
Requires:       perl(Text::Diff) >= 1.43

%description
Test::Differences provides an equivalent of the Unix diff utility for tests.
When the code under test returns multi-line strings, records, or data structures
and they are wrong, showing a diff is often exactly what you need.

%description -l ru
Test::Differences даёт “diff-представление” различий прямо в выводе тестов. Это
особенно полезно, когда код возвращает многострочные строки, записи или сложные
структуры данных, и нужно быстро увидеть, где именно произошло расхождение.

%prep
%setup -q -n Test-Differences-0.72

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1
%make_build

%install
%{__rm} -rf %{buildroot}
%{__make} pure_install DESTDIR=%{buildroot}
find %{buildroot} -type f -name .packlist -delete

%perl_process_packlist
%perl_gen_filelist
%{_fixperms} -c %{buildroot}

%check
%{__make} test

%files -f %{name}.files
%doc Changes README

%changelog
* Mon Jan 19 2026 NiceOS Team <niceos@ncsgp.ru> - 0.7200-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
