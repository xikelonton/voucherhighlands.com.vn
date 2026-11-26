"""Cài VPS tự kéo site voucherhighlands.com.vn từ GitHub (chạy 1 lần trên máy Long).

    python cai_dat_tu_keo.py

Làm gì: SSH vào VPS bằng user deploy (mật khẩu đọc từ %USERPROFILE%\\.highland-voucher\\credentials, không in ra),
cài git/rsync nếu thiếu, clone repo công khai vào ~/vhn-repo, thêm 1 dòng cron chạy vps/tu-keo.sh mỗi 10 phút.
Không đụng nginx, không đụng site khác. Lần chạy thử đầu tiên sẽ đồng bộ bản trên GitHub (giống bản đang chạy) và sao lưu bản cũ vào ~/vhn-backup.
Gỡ: crontab -e xoá dòng tu-keo.sh.
"""
import os, shlex, paramiko

HOST, USER = "14.225.224.190", "deploy"
REPO = "https://github.com/xikelonton/voucherhighlands.com.vn"
LINE = "*/10 * * * * $HOME/vhn-repo/vps/tu-keo.sh >> $HOME/vhn-tu-keo.log 2>&1"


def pw():
    for line in open(os.path.expanduser("~/.highland-voucher/credentials"), encoding="utf-8"):
        if line.startswith("SFTP_PASS="):
            return line.rstrip("\r\n").split("=", 1)[1]


p = pw()
c = paramiko.SSHClient(); c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
c.connect(HOST, username=USER, password=p, timeout=30)


def run(cmd, sudo=False):
    full = ("sudo -S -p '' bash -c " if sudo else "bash -c ") + shlex.quote(cmd)
    i, o, e = c.exec_command(full, timeout=600)
    if sudo:
        i.write(p + "\n"); i.flush()
    out = (o.read() + e.read()).decode(errors="replace")
    return o.channel.recv_exit_status(), out


rc, out = run("command -v git && command -v rsync && command -v flock")
if rc:
    print("Cài git/rsync...")
    rc, out = run("apt-get install -y git rsync util-linux >/dev/null", sudo=True)
    print("OK" if rc == 0 else "LỖI cài gói: " + out)
rc, out = run(f"[ -d ~/vhn-repo/.git ] || git clone -q --depth 1 {REPO} ~/vhn-repo; cd ~/vhn-repo && git log --oneline -1 && chmod +x vps/tu-keo.sh")
print("Repo:", out.strip())
rc, out = run(f"(crontab -l 2>/dev/null | grep -v 'vps/tu-keo.sh'; echo {shlex.quote(LINE)}) | crontab - && crontab -l | grep tu-keo")
print("Cron:", out.strip())
rc, out = run("~/vhn-repo/vps/tu-keo.sh >> ~/vhn-tu-keo.log 2>&1; echo exit=$?; tail -3 ~/vhn-tu-keo.log")
print("Chạy thử:", out.strip())
c.close()
print("XONG. Từ giờ mỗi lần có commit mới trên GitHub, site tự cập nhật trong 10 phút.")
