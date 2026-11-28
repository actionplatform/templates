import type { ReactNode } from "react";

export const metadata = {
  title: "{{ cookiecutter.project_name }}",
  description: "{{ cookiecutter.description }}",
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
