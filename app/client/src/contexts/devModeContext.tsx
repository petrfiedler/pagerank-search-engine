"use client";

import React, { createContext, useContext, useState } from "react";

interface DevModeContextType {
    isDevMode: boolean;
    toggleDevMode: () => void;
}

const DevModeContext = createContext<DevModeContextType | undefined>(undefined);

export const useDevMode = () => {
    const context = useContext(DevModeContext);
    if (!context) {
        throw new Error("useDevMode must be used within a DevModeProvider");
    }
    return context;
};

export const DevModeProvider: React.FC<{ children: React.ReactNode }> = ({
    children,
}) => {
    const [isDevMode, setIsDevMode] = useState<boolean>(true);

    const toggleDevMode = () => {
        setIsDevMode((prev) => !prev);
    };

    return (
        <DevModeContext.Provider value={{ isDevMode, toggleDevMode }}>
            {children}
        </DevModeContext.Provider>
    );
};
