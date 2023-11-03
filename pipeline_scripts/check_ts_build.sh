#!/bin/bash
apt-get update && apt-get -y install jq
cd $front_end_path
pwd
yarn --frozen-lockfile
npm install -g vue-tsc
if /usr/local/bin/npx tsc --noEmit && vue-tsc --noEmit; then
    echo "TypeScript build check succeeded."
    RESPONSE=$(curl -s -X GET "https://api.bitbucket.org/2.0/repositories/${BITBUCKET_REPO_FULL_NAME}/pullrequests/${BITBUCKET_PR_ID}" -H "Authorization: Bearer ${PR_ACCESS_TOKEN}")
    PARTICIPANTS=$(echo $RESPONSE | jq -r '.participants | map(select(.role == "PARTICIPANT" and .state == "changes_requested" and .approved == false).user.display_name) | join(", ")')
    if [ -n "$PARTICIPANTS" ]; then
        echo "PARTICIPANTS requesting changes: $PARTICIPANTS";
        echo "Case: Pass then remove requesting changes.";
        curl --request DELETE \
        --url "https://api.bitbucket.org/2.0/repositories/${BITBUCKET_REPO_FULL_NAME}/pullrequests/${BITBUCKET_PR_ID}/request-changes" \
        -H "Authorization: Bearer ${PR_ACCESS_TOKEN}"
    else
        echo "No requested changes found. Go to next step."
    fi
else
    echo "TypeScript build check failed. Requesting changes..."              
    # Curl: Request changes in PR
    curl -X POST "https://api.bitbucket.org/2.0/repositories/${BITBUCKET_REPO_FULL_NAME}/pullrequests/${BITBUCKET_PR_ID}/request-changes" \
    -H "Authorization: Bearer ${PR_ACCESS_TOKEN}" \
    -H "Accept: application/json"
    # Curl: Comment in PR
    curl -X POST "https://api.bitbucket.org/2.0/repositories/${BITBUCKET_REPO_FULL_NAME}/pullrequests/${BITBUCKET_PR_ID}/comments" \
    -H "Authorization: Bearer ${PR_ACCESS_TOKEN}" \
    -H "Content-Type: application/json" \
    -H "Accept: application/json" \
    -d '{
        "content": {
        "raw":"Please run `yarn ts_check` locally to fix the TypeScript build issues."
        }
    }'
fi