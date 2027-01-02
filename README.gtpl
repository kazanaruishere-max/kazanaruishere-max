<p align="center">
  <img src="https://raw.githubusercontent.com/kazanaruishere-max/kazanaruishere-max/main/banner.svg" width="100%" alt="banner" />
</p>

<!-- STATUS BADGE -->
<p align="center">
  <a href="https://github.com/kazanaruishere-max" target="_blank" rel="noreferrer">
    <img src="https://img.shields.io/github/followers/kazanaruishere-max?logo=github&style=for-the-badge&color=6e40c9&labelColor=1c1917&label=FOLLOWERS" />
  </a>
  <img src="https://komarev.com/ghpvc/?username=kazanaruishere-max&label=PROFILE+VIEWS&style=for-the-badge&color=6e40c9" alt="Profile views" />
</p>

---

### 📊 GitHub Metrics

<p align="center">
  <img src="https://raw.githubusercontent.com/kazanaruishere-max/kazanaruishere-max/main/github-metrics.svg" alt="GitHub Metrics" width="60%" />
</p>

- 📈 [Daily activity digest](ACTIVITY.md)

---

### 👷 Currently Working On
{{ range recentContributions 5 }}
- [{{ .Repo.Name }}]({{ .Repo.URL }}) - {{ .Repo.Description }}
{{- end }}

### 🌱 Latest Projects
{{ range recentRepos 5 }}
- [{{ .Name }}]({{ .URL }}) - {{ .Description }}
{{- end }}

### 🔨 Recent Pull Requests
{{ range recentPullRequests 5 }}
- [{{ .Title }}]({{ .URL }}) on [{{ .Repo.Name }}]({{ .Repo.URL }})
{{- end }}

### ⭐ Recent Stars
{{ range recentStars 5 }}
- [{{ .Repo.Name }}]({{ .Repo.URL }}) - {{ .Repo.Description }}
{{- end }}
