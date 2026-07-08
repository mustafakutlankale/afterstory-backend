"""Tests for Apple identity token verification (Task 5)."""

import pytest

from app.core.errors import ApiError
from app.services.apple import verify_apple_identity_token
from tests.helpers.apple_fake import make_apple_token, patch_jwks  # noqa: F401


@pytest.mark.asyncio
async def test_valid_token(patch_jwks):
    tok = make_apple_token(sub="apple-sub-1", aud="berat.secgin.After-Story")
    claims = await verify_apple_identity_token(tok)
    assert claims.sub == "apple-sub-1"


@pytest.mark.asyncio
async def test_wrong_audience_rejected(patch_jwks):
    tok = make_apple_token(sub="x", aud="com.someone.else")
    with pytest.raises(ApiError):
        await verify_apple_identity_token(tok)


@pytest.mark.asyncio
async def test_expired_rejected(patch_jwks):
    tok = make_apple_token(sub="x", aud="berat.secgin.After-Story", expired=True)
    with pytest.raises(ApiError):
        await verify_apple_identity_token(tok)


@pytest.mark.asyncio
async def test_missing_sub_rejected(patch_jwks):
    tok = make_apple_token(sub=None, aud="berat.secgin.After-Story")
    with pytest.raises(ApiError):
        await verify_apple_identity_token(tok)
