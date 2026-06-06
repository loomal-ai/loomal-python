# loomal-sdk — deprecated

> [!WARNING]
> **Loomal is now [Mailgent](https://mailgent.dev).** This package is deprecated — please migrate to **[`mailgent-sdk`](https://pypi.org/project/mailgent-sdk/)**.

`loomal-sdk` now ships as a **non-breaking compatibility shim**: existing code keeps working, but it defaults to `https://api.mailgent.dev` and accepts `MAILGENT_API_KEY` (falling back to `LOOMAL_API_KEY`), emitting a one-time `DeprecationWarning`. No new features will be added here.

## Migrate

```bash
pip uninstall loomal-sdk && pip install mailgent-sdk
```

```python
import os
from mailgent import Mailgent
client = Mailgent(api_key=os.environ["MAILGENT_API_KEY"])
```

- Docs: <https://docs.mailgent.dev>
- Migration guide: <https://docs.mailgent.dev/migrate>

## License
MIT
