import type { Metadata } from "next";
import { Inter } from "next/font/google";
import "./globals.css";
import { DevModeProvider } from "@/contexts/devModeContext";
import { DevModeToggler } from "@/components/DevModeToggler";

const inter = Inter({ subsets: ["latin"] });

export const metadata: Metadata = {
    title: "Woowle",
    description: "Your new favorite search engine",
};

export default function RootLayout({
    children,
}: Readonly<{
    children: React.ReactNode;
}>) {
    return (
        <DevModeProvider>
            <html lang="en">
                <body className={inter.className}>
                    {children} <DevModeToggler></DevModeToggler>
                </body>
            </html>
        </DevModeProvider>
    );
}
