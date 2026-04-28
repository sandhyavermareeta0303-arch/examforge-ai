"use client";

import { useEffect, useState, useTransition } from "react";

import {
  createAuthUser,
  deleteAuthUser,
  listAuthUsers,
  updateAuthUser,
  type AuthUser,
  type Role,
} from "../../../lib/api";
import { useAuth } from "../../../lib/auth-context";
import { RouteGuard } from "../../../components/route-guard";

const ROLES: Role[] = ["admin", "teacher", "student", "staff"];

function UsersInner() {
  const { session } = useAuth();
  const [users, setUsers] = useState<AuthUser[]>([]);
  const [error, setError] = useState<string | null>(null);
  const [info, setInfo] = useState<string | null>(null);
  const [isPending, startTransition] = useTransition();

  const [newUsername, setNewUsername] = useState("");
  const [newEmail, setNewEmail] = useState("");
  const [newPassword, setNewPassword] = useState("");
  const [newFullName, setNewFullName] = useState("");
  const [newRole, setNewRole] = useState<Role>("student");

  const refresh = () => {
    if (!session) return;
    startTransition(async () => {
      try {
        setUsers(await listAuthUsers(session.token));
      } catch (err) {
        setError(err instanceof Error ? err.message : "Failed to load users");
      }
    });
  };

  useEffect(() => {
    refresh();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [session?.token]);

  if (!session) return null;

  return (
    <main className="page-shell">
      <section className="hero">
        <div className="panel">
          <span className="eyebrow">RBAC</span>
          <h1 className="headline">User management</h1>
          <p className="muted">Create accounts, change roles, disable users, or delete them. Only admins see this page.</p>
        </div>
        <div className="panel">
          <span className="pill">Roles</span>
          <ul className="role-list">
            <li><span className="role-badge" data-role="admin">admin</span> Full platform control + user management</li>
            <li><span className="role-badge" data-role="teacher">teacher</span> Manage content + generate papers</li>
            <li><span className="role-badge" data-role="student">student</span> Generate practice papers + browse catalog</li>
            <li><span className="role-badge" data-role="staff">staff</span> Upload + index documents</li>
          </ul>
        </div>
      </section>

      <section className="panel">
        <span className="pill">Create user</span>
        <div className="form-grid">
          <label className="field">
            <span>Username</span>
            <input className="input" value={newUsername} onChange={(e) => setNewUsername(e.target.value)} placeholder="jdoe" />
          </label>
          <label className="field">
            <span>Email</span>
            <input className="input" type="email" value={newEmail} onChange={(e) => setNewEmail(e.target.value)} placeholder="user@school.edu" />
          </label>
          <label className="field">
            <span>Password</span>
            <input className="input" type="password" value={newPassword} onChange={(e) => setNewPassword(e.target.value)} placeholder="min 6 chars" />
          </label>
          <label className="field">
            <span>Full name</span>
            <input className="input" value={newFullName} onChange={(e) => setNewFullName(e.target.value)} placeholder="Jane Doe" />
          </label>
          <label className="field">
            <span>Role</span>
            <select className="select" value={newRole} onChange={(e) => setNewRole(e.target.value as Role)}>
              {ROLES.map((r) => (
                <option key={r} value={r}>{r}</option>
              ))}
            </select>
          </label>
        </div>
        <div className="cta-row">
          <button
            className="btn btn-primary"
            disabled={isPending}
            onClick={() => {
              setError(null);
              setInfo(null);
              startTransition(async () => {
                try {
                  await createAuthUser(session.token, {
                    username: newUsername,
                    email: newEmail,
                    password: newPassword,
                    full_name: newFullName,
                    role: newRole,
                  });
                  setInfo(`Created user ${newUsername} (${newRole}).`);
                  setNewUsername("");
                  setNewEmail("");
                  setNewPassword("");
                  setNewFullName("");
                  setNewRole("student");
                  refresh();
                } catch (err) {
                  setError(err instanceof Error ? err.message : "Failed to create user");
                }
              });
            }}
          >
            Create user
          </button>
        </div>
        {error ? <p className="error-box">{error}</p> : null}
        {info ? <p className="info-box">{info}</p> : null}
      </section>

      <section className="panel">
        <span className="pill">All users ({users.length})</span>
        <div className="table-shell">
          <table className="admin-table">
            <thead>
              <tr>
                <th>ID</th>
                <th>Username</th>
                <th>Email</th>
                <th>Full name</th>
                <th>Role</th>
                <th>Status</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              {users.map((user) => (
                <tr key={user.id}>
                  <td>{user.id}</td>
                  <td>{user.username}</td>
                  <td>{user.email}</td>
                  <td>{user.full_name}</td>
                  <td>
                    <select
                      className="select"
                      value={user.role}
                      disabled={user.id === session.user.id}
                      onChange={(e) => {
                        const role = e.target.value as Role;
                        startTransition(async () => {
                          try {
                            await updateAuthUser(session.token, user.id, { role });
                            refresh();
                          } catch (err) {
                            setError(err instanceof Error ? err.message : "Update failed");
                          }
                        });
                      }}
                    >
                      {ROLES.map((r) => (
                        <option key={r} value={r}>{r}</option>
                      ))}
                    </select>
                  </td>
                  <td>
                    <button
                      className={`btn btn-sm ${user.is_active ? "btn-secondary" : "btn-warn"}`}
                      disabled={user.id === session.user.id}
                      onClick={() => {
                        startTransition(async () => {
                          try {
                            await updateAuthUser(session.token, user.id, { is_active: !user.is_active });
                            refresh();
                          } catch (err) {
                            setError(err instanceof Error ? err.message : "Update failed");
                          }
                        });
                      }}
                    >
                      {user.is_active ? "Active" : "Disabled"}
                    </button>
                  </td>
                  <td>
                    <button
                      className="btn btn-sm btn-danger"
                      disabled={user.id === session.user.id}
                      onClick={() => {
                        if (!confirm(`Delete user ${user.username}?`)) return;
                        startTransition(async () => {
                          try {
                            await deleteAuthUser(session.token, user.id);
                            refresh();
                          } catch (err) {
                            setError(err instanceof Error ? err.message : "Delete failed");
                          }
                        });
                      }}
                    >
                      Delete
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>
    </main>
  );
}

export default function AdminUsersPage() {
  return (
    <RouteGuard roles={["admin"]}>
      <UsersInner />
    </RouteGuard>
  );
}
