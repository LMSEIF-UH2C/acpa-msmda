# ACPA/MSMDA — hosted experimental preview

Dedicated deployment branch based on the accepted candidate 09420373213e10951d2fca6239b480022c0a021c. This is not a formal v0.3.0 release, nor a new DOI. Keep the existing stable app untouched. The preview is for controlled online acceptance with synthetic inputs, not a public scientific validation.

Streamlit Community Cloud: create a NEW app from LMSEIF-UH2C/acpa-msmda, branch deploy/v030-preview, entrypoint app_preview.py, Python 3.12. Suggested subdomain acpa-msmda-v3 (availability not established). Deploy with preview OFF initially, then configure private/restricted viewer access in the dashboard BEFORE enabling the preview. Do not activate if independent access control is unavailable. Once access control is confirmed, set the top-level secret ACPA_HOSTED_PREVIEW = "1". Never enable internal review. No real student data. Do not replace the stable app or change its settings.

The wrapper creates a process-local temporary documentary registry from the accepted JSON snapshots, with 34 documentary leads and zero new recommendable entries. The original app.py, catalogue and candidate logic are unchanged. The preview secret is an operator flag, NOT an authentication mechanism. Server state is temporary. Verify logs, FR/AR/EN, navigation, documentary register, fictitious complementary configuration and abstention on the hosted app; report the actual URL and commit. Before broader diffusion, decide rights, privacy, version metadata and applicable release criteria separately.

[Streamlit deployment instructions](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy) · [Access control](https://docs.streamlit.io/deploy/streamlit-community-cloud/share-your-app)
