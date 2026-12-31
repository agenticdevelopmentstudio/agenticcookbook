
This section is informative; the names illustrate the rules and are not required forms.

| Name | Reading |
|---|---|
| `app/dashboard/page.js` in Next.js | The framework reads the name, so a team style of PascalCase does not change it |
| `user-profile.ts` for Angular's `UserProfile` | Angular's convention gives the hyphen, and the name reflects the class |
| `http_server_logs.h`, not `logs.h` | The name says which logs |
| `Header.tsx` beside `header.tsx` | One of the two is lost when the repository is cloned onto a file system that ignores case |
| `import Header from './header'` for `Header.tsx` | Can resolve on macOS and Windows and fail in a Linux build; `./Header` works on both |

