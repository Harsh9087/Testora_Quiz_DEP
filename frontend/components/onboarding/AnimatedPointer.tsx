"use client";

import React from "react";
import { TargetRect } from "./SpotlightOverlay";

export interface TooltipBox {
  top: number;
  left: number;
  width: number;
  height: number;
  placement: "top" | "bottom" | "left" | "right" | "bottom-sheet" | "top-sheet";
}

interface AnimatedPointerProps {
  targetRect: TargetRect | null;
  tooltipBox: TooltipBox | null;
  reducedMotion: boolean;
}

export default function AnimatedPointer({
  targetRect,
  tooltipBox,
  reducedMotion,
}: AnimatedPointerProps) {
  if (!targetRect || !tooltipBox) return null;

  const targetCx = targetRect.left + targetRect.width / 2;
  const targetCy = targetRect.top + targetRect.height / 2;

  let startX = tooltipBox.left + tooltipBox.width / 2;
  let startY = tooltipBox.top;
  let endX = targetCx;
  let endY = targetRect.bottom + 10;

  if (tooltipBox.placement === "bottom" || tooltipBox.placement === "bottom-sheet") {
    startX = Math.min(
      Math.max(tooltipBox.left + 28, targetCx),
      tooltipBox.left + tooltipBox.width - 28
    );
    startY = tooltipBox.top;
    endX = targetCx;
    endY = targetRect.bottom + 10;
  } else if (tooltipBox.placement === "top" || tooltipBox.placement === "top-sheet") {
    startX = Math.min(
      Math.max(tooltipBox.left + 28, targetCx),
      tooltipBox.left + tooltipBox.width - 28
    );
    startY = tooltipBox.top + tooltipBox.height;
    endX = targetCx;
    endY = targetRect.top - 10;
  } else if (tooltipBox.placement === "right") {
    startX = tooltipBox.left;
    startY = Math.min(
      Math.max(tooltipBox.top + 28, targetCy),
      tooltipBox.top + tooltipBox.height - 28
    );
    endX = targetRect.right + 10;
    endY = targetCy;
  } else if (tooltipBox.placement === "left") {
    startX = tooltipBox.left + tooltipBox.width;
    startY = Math.min(
      Math.max(tooltipBox.top + 28, targetCy),
      tooltipBox.top + tooltipBox.height - 28
    );
    endX = targetRect.left - 10;
    endY = targetCy;
  }

  // Clamp arrow endpoints cleanly within viewport
  const dist = Math.hypot(endX - startX, endY - startY);
  if (dist < 10) return null;

  // Compute smooth quadratic Bezier control point slightly curved toward movement axis
  const dx = endX - startX;
  const dy = endY - startY;
  const ctrlX =
    tooltipBox.placement === "left" || tooltipBox.placement === "right"
      ? startX + dx * 0.55
      : startX + dx * 0.18;
  const ctrlY =
    tooltipBox.placement === "left" || tooltipBox.placement === "right"
      ? startY + dy * 0.18
      : startY + dy * 0.55;

  const pathD = `M ${startX.toFixed(1)} ${startY.toFixed(1)} Q ${ctrlX.toFixed(1)} ${ctrlY.toFixed(1)} ${endX.toFixed(1)} ${endY.toFixed(1)}`;

  return (
    <svg
      className="fixed inset-0 w-full h-full pointer-events-none z-[9994]"
      aria-hidden="true"
    >
      <defs>
        <marker
          id="testora-tour-arrowhead"
          markerWidth="10"
          markerHeight="10"
          refX="7"
          refY="4.5"
          orient="auto"
          markerUnits="strokeWidth"
        >
          <path d="M 0 0 L 8 4.5 L 0 9 z" fill="#3B82F6" />
        </marker>
        <filter id="testora-arrow-glow" x="-30%" y="-30%" width="160%" height="160%">
          <feDropShadow dx="0" dy="2" stdDeviation="2.5" floodColor="#2563EB" floodOpacity="0.45" />
        </filter>
      </defs>

      {/* Soft halo stroke */}
      <path
        d={pathD}
        fill="none"
        stroke="rgba(255, 255, 255, 0.85)"
        strokeWidth="5"
        strokeLinecap="round"
        opacity="0.7"
      />

      {/* Primary Animated Pointer */}
      <path
        d={pathD}
        fill="none"
        stroke="#3B82F6"
        strokeWidth="2.8"
        strokeLinecap="round"
        strokeDasharray={reducedMotion ? undefined : "7 6"}
        markerEnd="url(#testora-tour-arrowhead)"
        filter="url(#testora-arrow-glow)"
      >
        {!reducedMotion && (
          <animate
            attributeName="stroke-dashoffset"
            from="26"
            to="0"
            dur="1.15s"
            repeatCount="indefinite"
          />
        )}
      </path>

      {/* Origin dot on tooltip edge */}
      <circle
        cx={startX}
        cy={startY}
        r="4"
        fill="#2563EB"
        stroke="#FFFFFF"
        strokeWidth="1.5"
      />
    </svg>
  );
}
