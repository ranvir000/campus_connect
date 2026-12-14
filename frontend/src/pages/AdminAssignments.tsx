import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { toast } from "sonner";
import { CheckCircle2, ClipboardList, Loader2 } from "lucide-react";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent } from "@/components/ui/card";
import { EmptyState, LoadError, PageHeader, Spinner, StatusBadge } from "@/components/bits";
import { apiErrorMessage, apiGet, apiPost } from "@/lib/api";
import { fmtDate } from "@/lib/format";
import type { Assignment } from "@/lib/types";

export default function AdminAssignments() {
  const queryClient = useQueryClient();
  const assignmentsQuery = useQuery({
    queryKey: ["faculty-assignments"],
    queryFn: () => apiGet<Assignment[]>("/academics/faculty/assignments"),
    refetchInterval: 15000,
  });

  const markSubmitted = useMutation({
    mutationFn: (id: string) => apiPost<Assignment>(`/academics/faculty/assignments/${id}/mark-submitted`),
    onSuccess: (assignment) => {
      void queryClient.invalidateQueries({ queryKey: ["faculty-assignments"] });
      void queryClient.invalidateQueries({ queryKey: ["assignments"] });
      toast.success(`Marked submitted: ${assignment.title}`);
    },
    onError: (error) => toast.error(apiErrorMessage(error)),
  });

  const assignments = assignmentsQuery.data ?? [];
  return (
    <div>
      <PageHeader
        title="Assignments"
        description="Review submission status and update assignments from the faculty workspace."
      />
      {assignmentsQuery.isLoading ? (
        <Spinner label="Loading assignments…" testid="faculty-assignments-loading" />
      ) : assignmentsQuery.isError ? (
        <LoadError what="assignments" />
      ) : assignments.length === 0 ? (
        <EmptyState icon={ClipboardList} title="No assignments" message="Assignments will appear here when they are published." testid="faculty-assignments-empty" />
      ) : (
        <div className="grid gap-4 md:grid-cols-2" data-testid="faculty-assignments-list">
          {assignments.map((assignment) => (
            <Card key={assignment.id} data-testid={`faculty-assignment-card-${assignment.id}`}>
              <CardContent className="space-y-3">
                <div className="flex items-start justify-between gap-3">
                  <Badge variant="secondary">{assignment.code}</Badge>
                  <StatusBadge status={assignment.status} testid={`faculty-assignment-status-${assignment.id}`} />
                </div>
                <h2 className="font-heading text-base font-semibold leading-snug tracking-tight">{assignment.title}</h2>
                <p className="text-sm text-muted-foreground">{assignment.subject}</p>
                <div className="flex items-center justify-between gap-3 border-t pt-3">
                  <span className="font-mono text-xs text-muted-foreground">
                    {assignment.status === "pending"
                      ? `Due ${fmtDate(assignment.due)}`
                      : assignment.status === "submitted"
                        ? `Submitted ${fmtDate(assignment.submitted_at ?? assignment.due)}`
                        : `Graded ${assignment.marks}/100`}
                  </span>
                  {assignment.status === "pending" ? (
                    <Button
                      size="sm"
                      data-testid={`faculty-assignment-submit-button-${assignment.id}`}
                      onClick={() => markSubmitted.mutate(assignment.id)}
                      disabled={markSubmitted.isPending}
                    >
                      {markSubmitted.isPending ? <Loader2 className="size-4 animate-spin" /> : <CheckCircle2 className="size-4" />}
                      Mark submitted
                    </Button>
                  ) : assignment.status === "graded" ? (
                    <Badge className="border-transparent bg-emerald-100 text-emerald-800 dark:bg-emerald-950 dark:text-emerald-300">
                      <CheckCircle2 className="size-3" /> {assignment.marks}/100
                    </Badge>
                  ) : (
                    <Badge variant="outline">Awaiting grade</Badge>
                  )}
                </div>
              </CardContent>
            </Card>
          ))}
        </div>
      )}
    </div>
  );
}
