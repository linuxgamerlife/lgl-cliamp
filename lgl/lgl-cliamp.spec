%global debug_package %{nil}

Name:           lgl-cliamp
Version:        1.62.0
Release:        2%{?dist}
Summary:        Fedora-focused customized build of the cliamp music player

License:        MIT
URL:            https://github.com/linuxgamerlife/lgl-cliamp
Source0:        %{name}-%{version}.tar.gz

BuildRequires:  gcc
BuildRequires:  golang >= 1.26
BuildRequires:  alsa-lib-devel
BuildRequires:  desktop-file-utils
BuildRequires:  flac-devel
BuildRequires:  libogg-devel
BuildRequires:  libvorbis-devel

Requires:       alsa-lib
Requires:       flac-libs
Requires:       libogg
Requires:       libvorbis
Recommends:     ffmpeg-free
Recommends:     yt-dlp

%description
LGL Cliamp is a Fedora-focused customized build of cliamp, a retro terminal
music player inspired by Winamp. It installs alongside the upstream cliamp
package with a separate binary, desktop entry, and icon.

%prep
%autosetup

%build
export CGO_ENABLED=1
export GOFLAGS="-mod=vendor"
go build -buildmode=pie -trimpath \
    -ldflags="-s -w -X main.version=v%{version}-%{release} -linkmode=external" \
    -o lgl-cliamp .

%install
install -Dpm0755 lgl-cliamp %{buildroot}%{_bindir}/lgl-cliamp
install -Dpm0644 lgl/lgl-cliamp.desktop %{buildroot}%{_datadir}/applications/lgl-cliamp.desktop
install -Dpm0644 lgl/lgl-cliamp.png %{buildroot}%{_datadir}/icons/hicolor/512x512/apps/lgl-cliamp.png
install -Dpm0644 lgl/lgl-cliamp.png %{buildroot}%{_datadir}/pixmaps/lgl-cliamp.png

desktop-file-validate %{buildroot}%{_datadir}/applications/lgl-cliamp.desktop

%files
%license LICENSE
%doc README.md lgl/CHANGELOG.md
%{_bindir}/lgl-cliamp
%{_datadir}/applications/lgl-cliamp.desktop
%{_datadir}/icons/hicolor/512x512/apps/lgl-cliamp.png
%{_datadir}/pixmaps/lgl-cliamp.png

%changelog
* Sat Dec 05 2026 LinuxGamerLife <linuxgamerlife@users.noreply.github.com> - 1.62.0-2
- Fix documentation path after README moved to the repository root

* Tue Aug 04 2026 LinuxGamerLife <linuxgamerlife@users.noreply.github.com> - 1.62.0-1
- Initial LGL Cliamp COPR package
