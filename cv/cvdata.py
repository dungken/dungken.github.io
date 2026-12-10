# -*- coding: utf-8 -*-
"""Shared, corrected CV content for Ha Van Dung, in vi / en / ja."""

CONTACT = {
    "loc_vi": "TP. Hồ Chí Minh, Việt Nam",
    "loc_en": "Ho Chi Minh City, Vietnam",
    "loc_ja": "ベトナム ホーチミン市",
    "phone": "+84 32 725 0461",
    "tel":   "+84327250461",
    "email": "dungken2211@gmail.com",
    "site":  "dungken.github.io",
    "github": "github.com/dungken",
    "linkedin": "linkedin.com/in/dungdev",
}

LABELS = {
 "vi": dict(summary="TÓM TẮT", exp="KINH NGHIỆM LÀM VIỆC", proj="DỰ ÁN",
            edu="HỌC VẤN", ach="THÀNH TÍCH", skills="KỸ NĂNG", langs="NGÔN NGỮ",
            stack="Công nghệ", links="Liên kết", present="Hiện tại", page="Trang"),
 "en": dict(summary="SUMMARY", exp="EXPERIENCE", proj="PROJECTS",
            edu="EDUCATION", ach="ACHIEVEMENTS", skills="SKILLS", langs="LANGUAGES",
            stack="Stack", links="Links", present="Present", page="Page"),
 "ja": dict(summary="概要", exp="職務経歴", proj="プロジェクト",
            edu="学歴", ach="受賞歴", skills="スキル", langs="語学",
            stack="技術スタック", links="リンク", present="現在", page="ページ"),
}

NAME = {"vi": "HÀ VĂN DŨNG", "en": "HA VAN DUNG", "ja": "ハー・ヴァン・ズン（HA VAN DUNG）"}
TITLE = {
 "vi": "Fullstack Engineer — AI Applications",
 "en": "Fullstack Engineer — AI Applications",
 "ja": "フルスタックエンジニア — AI アプリケーション",
}

SUMMARY = {
 "vi": "Kỹ sư fullstack với 20 tháng kinh nghiệm thực tế qua 4 công ty, làm chính trên .NET và React, dùng Python cho phần AI. "
       "Đã bàn giao hệ thống phục vụ hơn 76.000 người dùng thật, xây nền tảng quản lý giải đấu có đồng bộ thời gian thực nhiều thiết bị, "
       "và tự vận hành một sản phẩm học tiếng Nhật của riêng mình. Quan tâm tới việc đưa AI vào đúng chỗ trong luồng nghiệp vụ, "
       "kèm kiến trúc sạch, truy vấn nhanh và test có ý nghĩa.",
 "en": "Fullstack engineer with 20 months of professional experience across four companies, working mainly in .NET and React with Python on the AI side. "
       "Delivered systems serving 76,000+ real users, built a tournament platform with real-time multi-device synchronization, "
       "and designs, builds and runs a Japanese-learning product of my own. Focused on putting AI where it actually belongs in a workflow, "
       "backed by clean architecture, fast queries and tests that mean something.",
 "ja": "4社で20ヶ月の実務経験を持つフルスタックエンジニアです。.NET と React を中心に、AI 部分では Python を使います。"
       "76,000人以上の実利用者を抱えるシステムを納品し、複数端末のリアルタイム同期を備えた大会管理プラットフォームを構築しました。"
       "また、日本語学習プロダクトを自分で設計・開発・運用しています。"
       "AI を業務フローの正しい場所に組み込むことを重視し、クリーンなアーキテクチャ、速いクエリ、意味のあるテストで支えます。",
}

def exp(lang):
    if lang == "vi":
        return [
            dict(org="IVC ISB Japan", role="Fullstack Developer (.NET / React)",
                 meta="Toàn thời gian · TP.HCM", period="09/2026 – 10/2026",
                 stack=".NET, React, SQL Server, Background jobs, OpenClaw, LLM",
                 bullets=[
                   "Làm trực tiếp với khách Nhật trên hệ thống đặt lịch hẹn khám cho các phòng khám y tế.",
                   "Nhận task trải nhiều tầng: backend, job chạy nền, tối ưu truy vấn, phân trang và testing.",
                   "Tham gia dự án R\\&D nội bộ: thu thập và phân tích log website phục vụ marketing, kèm chatbot.",
                   "Code luồng tích hợp OpenClaw với chatbot; viết hook lọc đầu vào người dùng theo hai lớp — lọc từ khoá rồi lọc bằng AI.",
                 ]),
            dict(org="SST — Smart Sports Tablet", role="Fullstack Engineer (.NET / Vue / Flutter)",
                 meta="Toàn thời gian · Remote · Team 3 người", period="01/2026 – Hiện tại",
                 stack=".NET 9, EF Core, SQL Server, CQRS/MediatR, Vue 3, Flutter, BLoC, SignalR, SQLite, NUnit",
                 bullets=[
                   "Phụ trách phần fullstack của nền tảng quản lý giải đấu và câu lạc bộ bida, làm cùng một techlead và một bạn mobile.",
                   "Dựng backend .NET 9 theo Clean Architecture và CQRS/MediatR cho giải đấu, chấm điểm trận, bốc thăm, nhánh loại trực tiếp đơn và đôi, ca làm, chấm công, lương, khách thân thiết.",
                   "Đồng bộ điểm thời gian thực giữa nhiều tablet qua SignalR, kèm idempotency chống thao tác trùng và tự nối lại khi mạng chập chờn.",
                   "Làm luồng app tablet bằng Flutter với BLoC/Cubit và SQLite; xử lý cả lỗi đóng gói Gradle/JNI.",
                   "Viết test nghiệp vụ bằng NUnit, Moq và FluentAssertions. Hệ thống hiện quản lý 29 giải đấu và 149 người dùng.",
                 ]),
            dict(org="UEH University", role="Backend Developer",
                 meta="Bán thời gian · Remote · Làm một mình, có Senior review", period="08/2025 – 12/2025",
                 stack=".NET 9, ASP.NET Core, EF Core, SQL Server, CQRS/MediatR, FluentValidation, AutoMapper, jQuery",
                 bullets=[
                   "Hiện đại hoá cổng việc làm của Trường ĐH Kinh tế TP.HCM: chuyển hai cổng (ứng viên và quản trị) từ .NET cũ lên .NET 9.",
                   "Làm trên hơn 60 bảng SQL Server phục vụ 76.000+ ứng viên và 3.000 doanh nghiệp, kèm migration, sao lưu và bảo đảm toàn vẹn dữ liệu.",
                   "Hiện thực luồng tuyển dụng với CQRS/MediatR, FluentValidation và AutoMapper; dựng dịch vụ gửi email qua hàng đợi nền.",
                   "Toàn bộ code đi qua review của Senior, bám kiến trúc và quy trình release của khách.",
                 ]),
            dict(org="ITBee Solutions", role="Backend Developer Intern",
                 meta="Thực tập · Bán thời gian", period="04/2025 – 06/2025",
                 stack="ABP Framework, ASP.NET Core, SQL Server, Unit Testing, Agile/Scrum",
                 bullets=[
                   "Tham gia xây dựng ứng dụng web quy mô lớn trên ABP Framework và ASP.NET Core.",
                   "Thiết kế database schema và viết unit test, giữ độ bao phủ trên 80\\%.",
                   "Làm quen quy trình Agile/Scrum và chuẩn code review của công ty.",
                 ]),
        ]
    if lang == "en":
        return [
            dict(org="IVC ISB Japan", role="Fullstack Developer (.NET / React)",
                 meta="Full-time · Ho Chi Minh City", period="Sep 2026 – Oct 2026",
                 stack=".NET, React, SQL Server, background jobs, OpenClaw, LLM",
                 bullets=[
                   "Worked directly with the Japanese client on an appointment booking system for medical clinics.",
                   "Took on tasks across the stack: backend, background jobs, query optimization, pagination and testing.",
                   "Joined an internal R\\&D project collecting and analysing website logs for marketing, with a chatbot on top.",
                   "Implemented the OpenClaw integration flow for the chatbot and wrote hooks filtering user input in two layers — keyword matching first, then an AI filter.",
                 ]),
            dict(org="SST — Smart Sports Tablet", role="Fullstack Engineer (.NET / Vue / Flutter)",
                 meta="Full-time · Remote · Team of 3", period="Jan 2026 – Present",
                 stack=".NET 9, EF Core, SQL Server, CQRS/MediatR, Vue 3, Flutter, BLoC, SignalR, SQLite, NUnit",
                 bullets=[
                   "Own the fullstack side of a billiard tournament and club management platform, alongside a tech lead and a mobile developer.",
                   "Built the .NET 9 backend on Clean Architecture and CQRS/MediatR for tournaments, match scoring, draws, single and double elimination brackets, shifts, attendance, payroll and loyalty.",
                   "Real-time score synchronization across multiple tablets over SignalR, with backend idempotency against duplicate operations and automatic rejoin on unstable networks.",
                   "Built Flutter tablet flows with BLoC/Cubit and SQLite, including debugging Gradle/JNI packaging issues.",
                   "Covered business flows with NUnit, Moq and FluentAssertions. The system currently manages 29 tournaments and 149 users.",
                 ]),
            dict(org="UEH University", role="Backend Developer",
                 meta="Part-time · Remote · Solo delivery, senior-reviewed", period="Aug 2025 – Dec 2025",
                 stack=".NET 9, ASP.NET Core, EF Core, SQL Server, CQRS/MediatR, FluentValidation, AutoMapper, jQuery",
                 bullets=[
                   "Modernized the career portal of the University of Economics HCMC, migrating both the candidate and admin portals from legacy .NET to .NET 9.",
                   "Worked across 60+ SQL Server tables serving 76,000+ candidates and 3,000 companies, including migrations, backups and data-integrity checks.",
                   "Implemented recruitment workflows with CQRS/MediatR, FluentValidation and AutoMapper, plus a queued background email service.",
                   "Every change went through senior code review, following the client's architecture and release process.",
                 ]),
            dict(org="ITBee Solutions", role="Backend Developer Intern",
                 meta="Internship · Part-time", period="Apr 2025 – Jun 2025",
                 stack="ABP Framework, ASP.NET Core, SQL Server, unit testing, Agile/Scrum",
                 bullets=[
                   "Contributed to large-scale web applications built on ABP Framework and ASP.NET Core.",
                   "Designed database schemas and wrote unit tests, keeping coverage above 80\\%.",
                   "Learned the company's Agile/Scrum process and code review standards.",
                 ]),
        ]
    return [
        dict(org="IVC ISB Japan", role="フルスタック開発者 (.NET / React)",
             meta="正社員 · ホーチミン市", period="2026年9月 – 2026年10月",
             stack=".NET, React, SQL Server, バックグラウンドジョブ, OpenClaw, LLM",
             bullets=[
               "医療クリニック向けの予約システムで、日本のお客様と直接やり取りしながら開発しました。",
               "バックエンド、バックグラウンドジョブ、クエリ最適化、ページング、テストと複数の層にまたがるタスクを担当。",
               "社内 R\\&D プロジェクトに参加し、マーケティング向けの Web ログ収集・分析とチャットボットを扱いました。",
               "チャットボットと OpenClaw の連携フローを実装し、ユーザー入力を2段階（キーワード判定 → AI 判定）でフィルタリングするフックを作成しました。",
             ]),
        dict(org="SST — Smart Sports Tablet", role="フルスタックエンジニア (.NET / Vue / Flutter)",
             meta="正社員 · リモート · 3名チーム", period="2026年1月 – 現在",
             stack=".NET 9, EF Core, SQL Server, CQRS/MediatR, Vue 3, Flutter, BLoC, SignalR, SQLite, NUnit",
             bullets=[
               "ビリヤードの大会・店舗管理プラットフォームのフルスタック部分を担当。テックリードとモバイル担当との3名体制です。",
               "大会運営、試合のスコアリング、抽選、シングル／ダブルイリミネーションのトーナメント表、シフト、勤怠、給与、会員管理を、Clean Architecture と CQRS/MediatR により .NET 9 上に構築しました。",
               "SignalR で複数タブレット間のスコアをリアルタイム同期。重複操作を防ぐ冪等性と、回線が不安定なときの自動再接続を実装しました。",
               "Flutter と BLoC/Cubit、SQLite でタブレットアプリの画面フローを開発し、Gradle/JNI のパッケージング問題も解決しました。",
               "NUnit、Moq、FluentAssertions で業務ロジックのテストを作成。現在29の大会と149名のユーザーを管理しています。",
             ]),
        dict(org="UEH University", role="バックエンド開発者",
             meta="パートタイム · リモート · 単独開発（シニアレビューあり）", period="2025年8月 – 2025年12月",
             stack=".NET 9, ASP.NET Core, EF Core, SQL Server, CQRS/MediatR, FluentValidation, AutoMapper, jQuery",
             bullets=[
               "ホーチミン市経済大学の就職ポータルを刷新し、応募者向けと管理者向けの2つのポータルを旧 .NET から .NET 9 へ移行しました。",
               "76,000人以上の応募者と3,000社を支える60以上の SQL Server テーブルを扱い、マイグレーション、バックアップ、データ整合性の担保を実施しました。",
               "CQRS/MediatR、FluentValidation、AutoMapper で採用フローを実装し、バックグラウンドキュー経由のメール送信サービスを構築しました。",
               "すべてのコードはシニアのレビューを通し、お客様のアーキテクチャとリリース手順に従いました。",
             ]),
        dict(org="ITBee Solutions", role="バックエンド開発インターン",
             meta="インターン · パートタイム", period="2025年4月 – 2025年6月",
             stack="ABP Framework, ASP.NET Core, SQL Server, ユニットテスト, Agile/Scrum",
             bullets=[
               "ABP Framework と ASP.NET Core を用いた大規模 Web アプリケーションの開発に参加しました。",
               "データベーススキーマを設計し、ユニットテストを作成してカバレッジ80\\%以上を維持しました。",
               "Agile/Scrum の進め方と、会社のコードレビュー基準を習得しました。",
             ]),
    ]
