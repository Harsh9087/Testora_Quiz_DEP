"use client";

import React, { Suspense } from "react";
import { useSearchParams } from "next/navigation";
import { ClassroomWorkspace } from "./_components/ClassroomWorkspace";

function ClassroomsInner() {
  const sp = useSearchParams();
  return (
    <ClassroomWorkspace
      initialClassroomId={sp.get("id")}
      initialTab={sp.get("tab")}
      initialView={sp.get("view")}
    />
  );
}

export default function ClassroomsPage() {
  return (
    <Suspense fallback={<div className="p-8 text-center text-xs text-slate-400">Loading Classrooms...</div>}>
      <ClassroomsInner />
    </Suspense>
  );
}
