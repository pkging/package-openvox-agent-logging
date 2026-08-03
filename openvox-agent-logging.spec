%define gem_name logging
%define gem_cache_dir /opt/puppetlabs/puppet/share/gems

Summary:   A flexible and extendable logging library for Ruby
Name:      openvox-agent-%{gem_name}
Version:   2.4.0
Release:   1%{?dist}
Group:     Development/Languages
License:   MIT
URL:       https://rubygems.org/gems/%{gem_name}
Source0:   https://rubygems.org/gems/%{gem_name}-%{version}.gem
Requires:  openvox-agent >= 8
Requires:  openvox-agent < 9
Requires:  openvox-agent-little-plugger >= 1.1
Requires:  openvox-agent-little-plugger < 2
Requires:  /opt/puppetlabs/puppet/bin/gem
BuildArch: noarch
Obsoletes: puppet-agent-%{gem_name}


%description
Logging is a flexible logging library for use in Ruby programs based on the
design of Java's log4j library. It features a hierarchical logging system,
custom level names, multiple output destinations per log event, custom
formatting, and more.

%prep
%setup -q -c -T
cp -a %{SOURCE0} ./

%build

%install
mkdir -p %{buildroot}%{gem_cache_dir}
cp -a ./%{gem_name}-%{version}.gem %{buildroot}%{gem_cache_dir}

%files
%{gem_cache_dir}/%{gem_name}-%{version}.gem

%post
/opt/puppetlabs/puppet/bin/gem install --local %{gem_cache_dir}/%{gem_name}-%{version}.gem >/dev/null

%preun
if [ $1 == 0 ]; then  # uninstall
  /opt/puppetlabs/puppet/bin/gem uninstall -x -v %{version} %{gem_name} >/dev/null
else  # upgrade
  # Only uninstall on upgrade if there are multiple gem versions installed, as the package
  # is probably changing version, not only undergoing a release bump
  if ! /opt/puppetlabs/puppet/bin/gem list %{gem_name} | grep %{gem_name} | grep -q '(%{version})'; then
    /opt/puppetlabs/puppet/bin/gem uninstall -x -v %{version} %{gem_name} >/dev/null
  fi
fi

%changelog
* Mon Aug 03 2023 Lennart Betz <lbetz@prefork.de> - 2.4.0-1
- Release 2.4.0
* Fri Aug 30 2024 Lennart Betz <lennart.betz@netways.de> - 2.3.1-1
- Release 2.3.1
