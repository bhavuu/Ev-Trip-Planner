import './globals.css';
import type { Metadata } from 'next';

export const metadata: Metadata = {
  title: 'EV Trip Planner',
  description: 'Plan long-distance EV trips with charging stops',
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
