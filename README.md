# Medical Imaging Agent

FastAPI service that uses a local Ollama model through LangChain to analyze medical images into structured radiology findings.

## Quick Start

Make sure Ollama is running with the model, then start the service:

```bash
ollama pull gemma3
docker compose up --build
```

Send a POST request to `http://localhost:8000/api/v1/medical_imaging` with one or more `images` files and optional `text`.

## Features

- **Structured radiology output** - Returns imaging category, findings with severity and confidence, a clinical summary, recommendations, and a critical flag.
- **Local LLM via Ollama** - Calls an Ollama model such as gemma3 with structured output, configured through environment variables and run with Docker Compose.

## Communication

[GitHub Discussions](https://github.com/fathulfahmy/medical-imaging-agent/discussions) and [LinkedIn](https://www.linkedin.com/in/fathulfahmy) are available.

## Contributing

Contributions Welcome! You can contribute in the following ways.

- Create an Issue - [Propose a new feature](https://github.com/fathulfahmy/medical-imaging-agent/issues/new?template=feature-request.yml). [Report a bug](https://github.com/fathulfahmy/medical-imaging-agent/issues/new?template=bug-report.yml).
- Share - Share your thoughts on blog, social media, and others.
- Sponsor - Support the maintainers through GitHub Sponsors: [@fathulfahmy](https://github.com/sponsors/fathulfahmy).

For more details, see [CONTRIBUTING.md](CONTRIBUTING.md).

## Contributors

Thanks to [all contributors](https://github.com/fathulfahmy/medical-imaging-agent/graphs/contributors)!

## Authors

[Fathul Fahmy](https://github.com/fathulfahmy)

## License

Distributed under the MIT License. See [LICENSE](LICENSE) for more information.
