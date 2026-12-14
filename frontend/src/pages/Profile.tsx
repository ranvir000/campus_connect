import { toast } from "sonner";
import {
  GraduationCap,
  LogOut,
  Moon,
  ShieldCheck,
  Sun,
} from "lucide-react";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { PageHeader } from "@/components/bits";
import { endSession, useSession } from "@/lib/session";
import { useDarkTheme } from "@/lib/theme";

export default function Profile() {
  const { data } = useSession();
  const user = data?.user ?? null;
  const isAdmin = user?.role === "faculty";

  const [dark, setDark] = useDarkTheme();

  const toggleTheme = () => setDark(!dark);

  const initials = (user?.name ?? "")
    .split(" ")
    .map((p) => p[0])
    .slice(0, 2)
    .join("")
    .toUpperCase();

  const details: Array<[string, string | number]> = isAdmin
    ? [
        ["Designation", user?.designation ?? "—"],
        ["Department", user?.branch ?? "—"],
        ["Email", user?.email ?? "—"],
      ]
    : [
        ["Roll Number", user?.roll_no ?? "—"],
        ["Course", user?.branch ?? "—"],
        ["Semester", user?.semester ?? "—"],
        ["Batch", user?.batch ?? "—"],
        ["CGPA", user?.cgpa ?? "—"],
        ["Attendance", user?.attendance ?? "—"],
        ["Email", user?.email ?? "—"],
      ];

  return (
    <div className="max-w-3xl space-y-6">
      <PageHeader title="Profile & Settings" description="Your account details, appearance and session controls." />

      {/* identity card */}
      <Card>
        <CardContent className="flex flex-wrap items-center gap-4">
          <span className="grid size-16 place-items-center rounded-2xl bg-primary font-heading text-xl font-bold text-primary-foreground" data-testid="profile-avatar">
            {initials}
          </span>
          <div className="min-w-0 flex-1">
            <h2 className="font-heading text-xl font-bold tracking-tight" data-testid="profile-name">{user?.name}</h2>
            <p className="text-sm text-muted-foreground">{isAdmin ? user?.designation : user?.semester}</p>
          </div>
          <Badge className="border-transparent bg-[#DBEAFE] text-[#1E3A8A] dark:bg-[#1E3A8A]/40 dark:text-[#BFDBFE]">
            {isAdmin ? <ShieldCheck className="size-3" /> : <GraduationCap className="size-3" />}
            {isAdmin ? "Faculty" : "Student"}
          </Badge>
        </CardContent>
      </Card>

      {/* details */}
      <Card>
        <CardHeader>
          <CardTitle className="font-heading">{isAdmin ? "Department details" : "Academic details"}</CardTitle>
          <CardDescription>As per university records.</CardDescription>
        </CardHeader>
        <CardContent>
          <dl className="grid gap-x-6 gap-y-3 sm:grid-cols-2" data-testid="profile-details">
            {details.map(([k, v]) => (
              <div key={k} className="flex items-center justify-between gap-4 border-b pb-2">
                <dt className="font-mono text-xs font-semibold uppercase tracking-wider text-muted-foreground">{k}</dt>
                <dd className="text-sm font-medium">{v}</dd>
              </div>
            ))}
          </dl>
        </CardContent>
      </Card>

      {/* appearance + sign out */}
      <div className="grid gap-6 sm:grid-cols-2">
        <Card>
          <CardHeader>
            <CardTitle className="font-heading">Appearance</CardTitle>
            <CardDescription>Currently using the {dark ? "midnight" : "daylight"} theme.</CardDescription>
          </CardHeader>
          <CardContent>
            <Button variant="outline" data-testid="profile-theme-toggle-button" onClick={toggleTheme}>
              {dark ? <Sun className="size-4" /> : <Moon className="size-4" />}
              Switch to {dark ? "light" : "dark"} mode
            </Button>
          </CardContent>
        </Card>
        <Card>
          <CardHeader>
            <CardTitle className="font-heading">Session</CardTitle>
            <CardDescription>Sign out of CampusConnect on this device.</CardDescription>
          </CardHeader>
          <CardContent>
            <Button variant="destructive" data-testid="profile-logout-button" onClick={() => void endSession("/")}>
              <LogOut className="size-4" /> Sign out
            </Button>
          </CardContent>
        </Card>
      </div>
    </div>
  );
}
