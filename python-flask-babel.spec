# Copyright 2026 Wong Hoi Sing Edison <hswong3i@pantarei-design.com>
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

%global debug_package %{nil}

%global source_date_epoch_from_changelog 0

Name: python-flask-babel
Epoch: 100
Version: 5.0.0
Release: 1%{?dist}
BuildArch: noarch
Summary: Adds i18n/l10n support for Flask applications
License: BSD-3-Clause
URL: https://github.com/python-babel/flask-babel/tags
Source0: %{name}_%{version}.orig.tar.gz
BuildRequires: fdupes
BuildRequires: python-rpm-macros
BuildRequires: python3-devel
BuildRequires: python3-pip

%description
Implements i18n and l10n support for Flask. This is based on the Python
babel and pytz modules.

%prep
%autosetup -T -c -n %{name}_%{version}-%{release}
tar -zx -f %{S:0} --strip-components=1 -C .

%build
pip wheel \
    --no-deps \
    --no-build-isolation \
    --wheel-dir=dist \
    .

%install
pip install \
    --no-deps \
    --ignore-installed \
    --root=%{buildroot} \
    --prefix=%{_prefix} \
    dist/*.whl
find %{buildroot}%{python3_sitelib} -type f -name '*.pyc' -exec rm -rf {} \;
fdupes -qnrps %{buildroot}%{python3_sitelib}

%check

%if 0%{?suse_version} >= 1500
%package -n python%{python3_version_nodots}-flask-babel
Summary: Adds i18n/l10n support for Flask applications
Requires: python3
Requires: python3-Babel >= 2.12
Requires: python3-Flask >= 3.0
Requires: python3-Jinja2 >= 3.1
Requires: python3-tzdata
Provides: python3-flask-babel = %{epoch}:%{version}-%{release}
Provides: python3dist(flask-babel) = %{epoch}:%{version}-%{release}
Provides: python%{python3_version}-flask-babel = %{epoch}:%{version}-%{release}
Provides: python%{python3_version}dist(flask-babel) = %{epoch}:%{version}-%{release}
Provides: python%{python3_version_nodots}-flask-babel = %{epoch}:%{version}-%{release}
Provides: python%{python3_version_nodots}dist(flask-babel) = %{epoch}:%{version}-%{release}

%description -n python%{python3_version_nodots}-flask-babel
Implements i18n and l10n support for Flask. This is based on the Python
babel and pytz modules.

%files -n python%{python3_version_nodots}-flask-babel
%license LICENSE
%{python3_sitelib}/*
%endif

%if !(0%{?suse_version} >= 1500)
%package -n python3-flask-babel
Summary: Adds i18n/l10n support for Flask applications
Requires: python3
Requires: python3-babel >= 2.12
Requires: python3-flask >= 3.0
Requires: python3-jinja2 >= 3.1
Requires: python3-tzdata
Provides: python3-flask-babel = %{epoch}:%{version}-%{release}
Provides: python3dist(flask-babel) = %{epoch}:%{version}-%{release}
Provides: python%{python3_version}-flask-babel = %{epoch}:%{version}-%{release}
Provides: python%{python3_version}dist(flask-babel) = %{epoch}:%{version}-%{release}
Provides: python%{python3_version_nodots}-flask-babel = %{epoch}:%{version}-%{release}
Provides: python%{python3_version_nodots}dist(flask-babel) = %{epoch}:%{version}-%{release}

%description -n python3-flask-babel
Implements i18n and l10n support for Flask. This is based on the Python
babel and pytz modules.

%files -n python3-flask-babel
%license LICENSE
%{python3_sitelib}/*
%endif

%changelog
