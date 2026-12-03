"use client";

import React from "react";

export interface TargetRect {
  top: number;
  left: number;
  width: number;
  height: number;
  right: number;
  bottom: number;
}

interface SpotlightOverlayProps {
  targetRect: TargetRect | null;
  allowTargetClick: boolean;
  reducedMotion: boolean;
  onBackdropClick?: () => void;
}

export default function SpotlightOverlay({
  targetRect,
  allowTargetClick,
  reducedMotion,
  onBackdropClick,
}: SpotlightOverlayProps) {
  const padding = 8;
  const radius = 14;

  const cutout = targetRect
    ? {
        x: Math.max(4, targetRect.left - padding),
        y: Math.max(4, targetRect.top - padding),
        width: Math.max(24, targetRect.width + padding * 2),
        height: Math.max(24, targetRect.height + padding * 2),
      }
    : null;

  return (
    <div
      className="fixed inset-0 z-[9990] pointer-events-none select-none"
      aria-hidden="true"
    >
      {/* Dimmed Backdrop with SVG Even-Odd Cutout */}
      <svg className="fixed inset-0 w-full h-full pointer-events-none">
        <defs>
          <mask id="testora-tour-spotlight-mask">
            <rect x="0" y="0" width="100%" height="100%" fill="white" />
            {cutout && (
              <rect
                x={cutout.x}
                y={cutout.y}
                width={cutout.width}
                height={cutout.height}
                rx={radius}
                ry={radius}
                fill="black"
              />
            )}
          </mask>
        </defs>
        <rect
          x="0"
          y="0"
          width="100%"
          height="100%"
          fill="rgba(15, 23, 42, 0.58)"
          mask="url(#testora-tour-spotlight-mask)"
          className={reducedMotion ? "" : "transition-all duration-200"}
        />
      </svg>

      {/* 4 Quadrant Click Shields Around Cutout (blocks accidental clicks on unrelated background buttons) */}
      {cutout ? (
        <>
          <div
            onClick={onBackdropClick}
            className="fixed left-0 right-0 top-0 pointer-events-auto"
            style={{ height: Math.max(0, cutout.y) }}
          />
          <div
            onClick={onBackdropClick}
            className="fixed left-0 right-0 bottom-0 pointer-events-auto"
            style={{ top: cutout.y + cutout.height }}
          />
          <div
            onClick={onBackdropClick}
            className="fixed left-0 pointer-events-auto"
            style={{
              top: cutout.y,
              height: cutout.height,
              width: Math.max(0, cutout.x),
            }}
          />
          <div
            onClick={onBackdropClick}
            className="fixed right-0 pointer-events-auto"
            style={{
              top: cutout.y,
              height: cutout.height,
              left: cutout.x + cutout.width,
            }}
          />

          {/* Explanation Mode safety shield inside cutout prevents unintended form/button activation */}
          {!allowTargetClick && (
            <div
              className="fixed pointer-events-auto cursor-default"
              style={{
                top: cutout.y,
                left: cutout.x,
                width: cutout.width,
                height: cutout.height,
                borderRadius: radius,
              }}
            />
          )}

          {/* Crisp Blue Glow Ring around highlighted target */}
          <div
            className={`fixed pointer-events-none border-2 border-[#3B82F6] dark:border-[#60A5FA] shadow-[0_0_0_4px_rgba(37,99,235,0.22),0_10px_30px_rgba(37,99,235,0.25)] ${
              reducedMotion ? "" : "transition-all duration-200"
            }`}
            style={{
              top: cutout.y,
              left: cutout.x,
              width: cutout.width,
              height: cutout.height,
              borderRadius: radius,
            }}
          >
            {!reducedMotion && allowTargetClick && (
              <span className="absolute -top-2 -right-2 flex h-4 w-4">
                <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-blue-400 opacity-75" />
                <span className="relative inline-flex rounded-full h-4 w-4 bg-blue-600 border-2 border-white dark:border-slate-900" />
              </span>
            )}
          </div>
        </>
      ) : (
        <div
          onClick={onBackdropClick}
          className="fixed inset-0 pointer-events-auto"
        />
      )}
    </div>
  );
}
