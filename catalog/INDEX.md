# Brevo action catalog: index

2172 actions. Columns: id, surface (public = REST API key, private = web-app session, mcp = official MCP server), kind, status (verified > replayed > captured > documented > inferred), name.
Details for any action: `bin/brevo describe <id>`. Search: `bin/brevo search <words>`.

## Account and settings (456)

| id | surface | kind | status | name |
|---|---|---|---|---|
| `account.get_header_info` | private | read | captured | Get signed-in user, organization and enabled apps |
| `account_settings.add_authorized_ips` | private | account_security | inferred | Authorise IP addresses |
| `account_settings.add_domain` | private | write | verified | Add a sending domain |
| `account_settings.add_payment_card` | private | billing | inferred | Add a payment card |
| `account_settings.close_account` | private | destructive | inferred | Close the account permanently |
| `account_settings.create_sender` | private | write | verified | Add a sender |
| `account_settings.delete_authorized_ips` | private | account_security | inferred | Remove authorised IP addresses |
| `account_settings.delete_domain` | private | destructive | verified | Delete a sending domain |
| `account_settings.delete_sender` | private | destructive | verified | Delete a sender |
| `account_settings.enable_two_factor_sms` | private | account_security | inferred | Start enabling SMS two-factor authentication |
| `account_settings.get_account_validation_status` | private | read | verified | Get account sending-compliance status |
| `account_settings.get_app` | private | read | verified | Get an integration app details |
| `account_settings.get_app_store_account_info` | private | read | verified | Get app store account context |
| `account_settings.get_billing_account_info` | private | read | verified | Get billing account context |
| `account_settings.get_billing_address` | private | read | verified | Get billing information |
| `account_settings.get_billing_currency` | private | read | verified | Get billing currency |
| `account_settings.get_content_localization_settings` | private | read | verified | Get multi-language content settings |
| `account_settings.get_credit_balance` | private | read | verified | Get account credit balance |
| `account_settings.get_credits_usage` | private | read | verified | Get credits and usage |
| `account_settings.get_current_plan` | private | read | verified | Get the current plan |
| `account_settings.get_dedicated_ip_count` | private | read | verified | Get number of dedicated IPs owned |
| `account_settings.get_dedicated_ip_price` | private | read | verified | Get dedicated IP price |
| `account_settings.get_deliverability_score` | private | read | verified | Get deliverability score breakdown |
| `account_settings.get_deliverability_score_history` | private | read | verified | Get deliverability score history |
| `account_settings.get_deliverability_support_data` | private | read | captured | Get deliverability support eligibility |
| `account_settings.get_domain_config` | private | read | verified | Get a domain's full DNS configuration |
| `account_settings.get_domain_dns_records` | private | read | verified | Get the DNS records to publish for a domain |
| `account_settings.get_general_settings` | private | read | verified | Get general account settings |
| `account_settings.get_ip_protection_settings` | private | read | verified | Get authorised-IP protection settings |
| `account_settings.get_profile` | private | read | verified | Get my profile |
| `account_settings.get_saml_config` | private | read | inferred | Get SAML single sign-on configuration |
| `account_settings.get_sender` | private | read | verified | Get a sender |
| `account_settings.get_sender_settings_permissions` | private | read | verified | Get sender/IP feature flags and permissions |
| `account_settings.get_sending_cadence` | private | read | verified | Get sending cadence settings |
| `account_settings.get_special_discount_info` | private | read | verified | Get special discount offer |
| `account_settings.get_two_factor_setup` | private | read | verified | Get two-factor authentication setup |
| `account_settings.get_upcoming_invoice` | private | read | verified | Get the upcoming invoice estimate |
| `account_settings.get_user_invitation_limit` | private | read | verified | Get how many users can be invited |
| `account_settings.get_user_management_info` | private | read | verified | Get my user-management context |
| `account_settings.invite_users` | private | account_security | inferred | Invite users |
| `account_settings.list_active_dedicated_ips` | private | read | verified | List active dedicated IPs |
| `account_settings.list_activity_log_members` | private | read | verified | List members for the activity log filter |
| `account_settings.list_app_categories` | private | read | verified | List app store categories |
| `account_settings.list_authorized_ips` | private | read | verified | List authorised IP addresses |
| `account_settings.list_available_dedicated_ips` | private | read | verified | List dedicated IPs available to senders |
| `account_settings.list_credit_notes` | private | read | verified | List credit notes and refunds |
| `account_settings.list_dedicated_ips` | private | read | verified | List dedicated IPs |
| `account_settings.list_dns_providers` | private | read | verified | List supported DNS providers |
| `account_settings.list_domains` | private | read | verified | List sending domains |
| `account_settings.list_installed_integrations` | private | read | verified | List installed integrations |
| `account_settings.list_integry_integrations` | private | read | verified | List embedded (Integry) integrations |
| `account_settings.list_invoices` | private | read | verified | List invoices |
| `account_settings.list_partner_users` | private | read | verified | List partner (agency) users |
| `account_settings.list_payment_methods` | private | read | verified | List payment methods |
| `account_settings.list_plans` | private | read | verified | List available plans and prices |
| `account_settings.list_senders` | private | read | verified | List senders |
| `account_settings.list_timezones` | private | read | verified | List timezones |
| `account_settings.list_user_plans` | private | read | verified | List plans for a product and term |
| `account_settings.list_users` | private | read | verified | List users of the organization |
| `account_settings.list_virtual_bank_accounts` | private | read | verified | List virtual bank accounts for transfers |
| `account_settings.search_activity_logs` | private | read | verified | Search the user activity (audit) log |
| `account_settings.send_sender_verification_code` | private | sends_messages | verified | Send a sender verification code |
| `account_settings.set_domain_config_option` | private | write | verified | Choose how a domain is authenticated |
| `account_settings.update_billing_address` | private | billing | inferred | Update billing information |
| `account_settings.update_content_localization_settings` | private | write | inferred | Configure languages for multi-language emails |
| `account_settings.update_email_overload` | private | write | inferred | Set email overload prevention |
| `account_settings.update_frequency_cap` | private | write | inferred | Set the email frequency cap |
| `account_settings.update_general_settings` | private | write | verified | Update general settings and notification preferences |
| `account_settings.update_ip_protection_settings` | private | account_security | inferred | Turn IP blocking on/off for API or SMTP keys |
| `account_settings.update_localization` | private | write | verified | Change interface language and timezone |
| `account_settings.update_profile` | private | write | verified | Update my profile and company details |
| `account_settings.update_sender` | private | write | verified | Rename a sender |
| `account_settings.upgrade_plan_checkout` | private | billing | inferred | Upgrade the plan (checkout) |
| `account_settings.validate_sender` | private | read | verified | Pre-check a sender address |
| `account_settings.verify_domain_records` | private | read | verified | Check a domain's DNS records |
| `inferred.account.change_legacy_interface_language` | private | write | inferred | Change the interface language (legacy pages) |
| `inferred.account.classify_website_as_ecommerce` | private | read | inferred | Check whether a website domain is an ecommerce store |
| `inferred.account.close_account` | private | destructive | inferred | Close the account |
| `inferred.account.configure_ai_agents` | private | write | inferred | Turn AI assistants on or off |
| `inferred.account.dismiss_notification_banner` | private | write | inferred | Dismiss the notification banner |
| `inferred.account.enable_app` | private | write | inferred | Activate an app on the account |
| `inferred.account.get_app_access_info` | private | read | inferred | Check whether an app needs an upgrade or a permission |
| `inferred.account.get_close_account_token` | private | account_security | inferred | Get the token needed to close the account |
| `inferred.account.get_compliance_status` | private | read | inferred | Get my account's compliance status |
| `inferred.account.get_legacy_plan_status` | private | read | inferred | Get plan type and limits (legacy pages) |
| `inferred.account.get_onboarding_experience` | private | read | inferred | Check whether the onboarding checklist is shown |
| `inferred.account.get_plan_upgrade_redirect_url` | private | billing | inferred | Get the plan upgrade link for a gated feature |
| `inferred.account.get_support_chat_widget_settings` | private | read | inferred | Get the support chat (Intercom) widget settings |
| `inferred.account.leave_organization` | private | destructive | inferred | Leave an organization I am a member of |
| `inferred.account.list_active_corporate_users` | private | read | inferred | List active users of the corporate (master) account |
| `inferred.account.list_connected_organizations` | private | read | inferred | List organizations my user is connected to |
| `inferred.account.list_my_organizations` | private | read | inferred | List the organizations I can switch to |
| `inferred.account.list_support_tickets` | private | read | inferred | List my support tickets |
| `inferred.account.log_user_activity` | private | write | inferred | Record a user activity event |
| `inferred.account.mark_notifications_read` | private | write | inferred | Mark notifications as read |
| `inferred.account.request_account_validation` | private | write | inferred | Request validation of my account |
| `inferred.account.request_app_permission` | private | sends_messages | inferred | Ask the account owner for access to an app |
| `inferred.account.submit_deliverability_support_request` | private | sends_messages | inferred | Send a deliverability support request |
| `inferred.account.switch_organization` | private | write | inferred | Switch to another organization |
| `inferred.account.update_compliance_step` | private | write | inferred | Update my compliance checklist step |
| `inferred.account_security.authorise_detected_ips` | private | account_security | inferred | Authorise detected IP addresses |
| `inferred.account_security.bulk_add_authorised_ips` | private | account_security | inferred | Add authorised IP addresses in bulk |
| `inferred.account_security.delete_authorised_ips` | private | account_security | inferred | Remove authorised IP addresses |
| `inferred.account_security.request_step_up_challenge` | private | account_security | inferred | Request a step-up verification challenge |
| `inferred.account_security.update_ip_protection_toggles` | private | account_security | inferred | Turn IP protection settings on or off |
| `inferred.account_security.verify_step_up_code` | private | account_security | inferred | Submit a step-up verification code |
| `inferred.app_store.activate_installed_integration` | private | integration | inferred | Activate an installed integration |
| `inferred.app_store.deactivate_installed_integration` | private | integration | inferred | Deactivate an installed integration |
| `inferred.app_store.delete_installed_integration` | private | destructive | inferred | Delete an installed integration |
| `inferred.app_store.delete_integry_integration` | private | destructive | inferred | Delete an Integry integration |
| `inferred.app_store.delete_plugin_connection` | private | destructive | inferred | Delete a plugin connection |
| `inferred.app_store.disable_integry_integration` | private | integration | inferred | Disable an Integry integration |
| `inferred.app_store.download_integration_error_file` | private | read | inferred | Download the error report of an integration sync |
| `inferred.app_store.enable_integry_integration` | private | integration | inferred | Enable an Integry integration |
| `inferred.app_store.get_csrf_token` | private | read | inferred | Get a CSRF token for an app-store form |
| `inferred.app_store.get_installed_integration` | private | read | inferred | Get an installed integration and its sync status |
| `inferred.app_store.list_integration_sync_errors` | private | read | inferred | List the sync errors of an installed integration |
| `inferred.app_store.list_plugin_connections` | private | read | replayed | List the plugin connections of the account |
| `inferred.app_store.run_integration_sync` | private | integration | inferred | Run a sync of an installed integration |
| `inferred.app_store.send_feedback` | private | write | inferred | Send feedback about the app store to Brevo |
| `inferred.billing.add_card_payment_method` | private | billing | inferred | Add a card as payment method (legacy billing) |
| `inferred.billing.add_direct_debit_payment_method` | private | billing | inferred | Add a direct debit payment method (legacy billing) |
| `inferred.billing.apply_pricing_code` | private | billing | inferred | Apply a pricing code to the plans |
| `inferred.billing.cancel_plan` | private | billing | inferred | Cancel the subscription plan |
| `inferred.billing.checkout_cart` | private | billing | inferred | Pay for the billing cart |
| `inferred.billing.confirm_addon_downgrade` | private | billing | inferred | Confirm an add-on downgrade |
| `inferred.billing.create_payment_setup_intent` | private | billing | inferred | Start adding a payment method through the card provider (legacy billing) |
| `inferred.billing.delete_payment_method` | private | billing | inferred | Delete a saved payment method |
| `inferred.billing.disable_onboarding_plan_flow` | private | write | inferred | Skip the onboarding plan-selection flow |
| `inferred.billing.download_direct_debit_mandate` | private | read | inferred | Download a direct-debit mandate |
| `inferred.billing.estimate_addon_downgrade` | private | billing | inferred | Estimate the refund of an add-on downgrade |
| `inferred.billing.estimate_push_credits_purchase` | private | billing | inferred | Estimate the price of extra web push credits |
| `inferred.billing.estimate_push_credits_purchase_legacy` | private | billing | inferred | Estimate the price of extra web push credits (legacy billing) |
| `inferred.billing.estimate_seat_addon_downgrade` | private | billing | inferred | Estimate the refund for removing a user seat |
| `inferred.billing.estimate_seat_purchase` | private | billing | inferred | Estimate the price of extra user seats |
| `inferred.billing.get_active_plan` | private | read | inferred | Get the active subscription plan |
| `inferred.billing.get_addon_pricing` | private | read | inferred | Get pricing of an add-on |
| `inferred.billing.get_addon_usage` | private | read | inferred | Get current usage of an add-on |
| `inferred.billing.get_billing_account_information` | private | read | replayed | Get billing account information |
| `inferred.billing.get_billing_address` | private | read | inferred | Get billing address and tax details |
| `inferred.billing.get_billing_currency` | private | read | replayed | Get the account's billing currency |
| `inferred.billing.get_cart` | private | read | inferred | Get the billing cart |
| `inferred.billing.get_onboarding_email_package_pricing` | private | read | inferred | Get email plan pricing for the onboarding plan flow |
| `inferred.billing.get_onboarding_prepaid_email_pricing` | private | read | inferred | Get prepaid email credit pricing for the onboarding plan flow |
| `inferred.billing.get_onboarding_sms_addon_pricing` | private | read | inferred | Get SMS credit pricing for the onboarding plan flow |
| `inferred.billing.get_plan_estimation` | private | read | inferred | Get price estimation for a plan |
| `inferred.billing.list_active_addons` | private | read | inferred | List active add-ons |
| `inferred.billing.list_credit_notes` | private | read | inferred | List credit notes |
| `inferred.billing.list_invoices` | private | read | inferred | List invoices |
| `inferred.billing.list_marketing_addon_prices` | private | read | inferred | List marketing add-on prices (web push credits) |
| `inferred.billing.list_package_plans` | private | read | inferred | List available plans and recurring add-ons |
| `inferred.billing.list_payment_methods` | private | read | inferred | List saved payment methods |
| `inferred.billing.pause_plan` | private | billing | inferred | Pause the subscription plan |
| `inferred.billing.purchase_push_credits` | private | billing | inferred | Buy extra web push credits with the saved payment method |
| `inferred.billing.purchase_push_credits_legacy` | private | billing | inferred | Buy extra web push credits (legacy billing) |
| `inferred.billing.purchase_seats_one_click` | private | billing | inferred | Buy extra user seats with the saved payment method |
| `inferred.billing.reinstate_plan` | private | billing | inferred | Reinstate a cancelled plan |
| `inferred.billing.resume_plan` | private | billing | inferred | Resume a paused plan |
| `inferred.billing.review_downgrade_to_lite` | private | read | inferred | Review a downgrade to the Lite plan |
| `inferred.billing.set_default_payment_method` | private | billing | inferred | Set the default payment method |
| `inferred.billing.start_paypal_payment_method` | private | billing | inferred | Start adding PayPal as a payment method |
| `inferred.billing.submit_card_3ds_challenge` | private | billing | inferred | Submit the 3-D Secure challenge result for a card being added (legacy billing) |
| `inferred.billing.submit_card_payment_details` | private | billing | inferred | Submit 3-D Secure identification for a card being added (legacy billing) |
| `inferred.billing.sync_payment_method` | private | billing | inferred | Finish adding a payment method after provider confirmation (legacy billing) |
| `inferred.billing.toggle_cart_term` | private | billing | inferred | Switch the cart between monthly and yearly billing |
| `inferred.billing.update_billing_address` | private | billing | inferred | Update billing address and tax details |
| `inferred.billing.update_cart` | private | billing | inferred | Put a plan or add-ons in the billing cart |
| `inferred.dedicated_ips.associate_domain` | private | write | inferred | Associate a domain with a dedicated IP |
| `inferred.dedicated_ips.change_dkim_domain` | private | write | inferred | Change the DKIM signing domain of a dedicated IP |
| `inferred.dedicated_ips.check_a_record_exists` | private | read | inferred | Check whether a domain already has an A record |
| `inferred.dedicated_ips.check_ip_record` | private | read | inferred | Check a DNS record of a dedicated IP setup |
| `inferred.dedicated_ips.disable_auto_warmup` | private | destructive | inferred | Turn off automatic warm-up of a dedicated IP |
| `inferred.dedicated_ips.disassociate_domain` | private | destructive | inferred | Detach the domain from a dedicated IP |
| `inferred.dedicated_ips.enable_auto_warmup` | private | write | inferred | Turn on automatic warm-up of a dedicated IP |
| `inferred.dedicated_ips.get_cloudflare_setup_status` | private | read | inferred | Get the status of an automatic DNS setup for a dedicated IP |
| `inferred.dedicated_ips.list_active_ips` | private | read | inferred | List active dedicated IPs |
| `inferred.dedicated_ips.list_available_ips` | private | read | inferred | List dedicated IPs available for a domain |
| `inferred.dedicated_ips.list_ips` | private | read | inferred | List dedicated IPs |
| `inferred.dedicated_ips.start_cloudflare_setup_for_ip` | private | integration | inferred | Start automatic DNS setup with Cloudflare for a dedicated IP |
| `inferred.dedicated_ips.toggle_transactional` | private | write | inferred | Use a dedicated IP for transactional emails or not |
| `inferred.deliverability.get_recommendations` | private | read | inferred | Get deliverability recommendations |
| `inferred.domains.add_domain` | private | write | inferred | Add a sending domain |
| `inferred.domains.assign_dedicated_ip_to_domain` | private | write | inferred | Assign a dedicated IP to a domain |
| `inferred.domains.authenticate_domain` | private | write | inferred | Authenticate a domain |
| `inferred.domains.authenticate_shared_domain` | private | write | inferred | Authenticate a domain from a share link |
| `inferred.domains.check_domain_record` | private | read | inferred | Check one DNS record of a domain |
| `inferred.domains.check_domain_records` | private | read | inferred | Check all DNS records of a domain |
| `inferred.domains.check_entri_support` | private | integration | inferred | Check whether a domain can be set up automatically (Entri) |
| `inferred.domains.check_shared_domain_records` | private | read | inferred | Check the DNS records of a domain from a share link |
| `inferred.domains.check_shared_domain_records_for_auto_setup` | private | read | inferred | Check shared-domain DNS records before automatic setup |
| `inferred.domains.delete_domain` | private | destructive | inferred | Delete a sending domain |
| `inferred.domains.detect_domain_provider` | private | read | inferred | Detect the DNS provider of a domain |
| `inferred.domains.get_dns_setup_instructions` | private | read | inferred | Get DNS setup instructions for a domain and provider |
| `inferred.domains.get_domain_by_name` | private | read | inferred | Look up a domain by name |
| `inferred.domains.get_domain_config` | private | read | inferred | Get the DNS records expected for a domain |
| `inferred.domains.get_entri_token` | private | integration | inferred | Get a token for automatic DNS setup (Entri) |
| `inferred.domains.get_shared_dns_setup_instructions` | private | read | inferred | Get DNS setup instructions from a share link |
| `inferred.domains.get_shared_domain_config` | private | read | inferred | Get the DNS records of a domain from a share link |
| `inferred.domains.get_shared_domain_info` | private | read | inferred | Get the status of a domain from a share link |
| `inferred.domains.list_authenticated_domains` | private | read | inferred | List authenticated domains |
| `inferred.domains.list_domain_providers` | private | read | inferred | List known DNS providers |
| `inferred.domains.list_domains_without_dedicated_ip` | private | read | inferred | List domains not attached to a dedicated IP |
| `inferred.domains.list_shared_domains` | private | read | inferred | List domains shared by the parent account |
| `inferred.domains.log_domain_action` | private | write | inferred | Record a domain re-authentication in the audit trail |
| `inferred.domains.set_branded_subdomain` | private | write | inferred | Set the branded sub-domain of a domain |
| `inferred.domains.set_domain_config_option` | private | write | inferred | Choose the DNS setup option of a domain |
| `inferred.domains.share_domain_authentication` | private | sends_messages | inferred | Email domain authentication instructions to someone |
| `inferred.domains.start_cloudflare_setup` | private | integration | inferred | Start automatic DNS setup with Cloudflare for a domain |
| `inferred.domains.start_cloudflare_setup_from_share_link` | private | integration | inferred | Start automatic DNS setup with Cloudflare from a share link |
| `inferred.domains.unauthenticate_domain` | private | destructive | inferred | Mark a domain as not authenticated |
| `inferred.domains.update_domain_provider` | private | write | inferred | Set the DNS provider of a domain |
| `inferred.ingestion.cancel_source_sync` | private | write | inferred | Cancel a running data source sync |
| `inferred.ingestion.create_integration` | private | integration | inferred | Create a data integration |
| `inferred.ingestion.create_source` | private | write | inferred | Create a data source |
| `inferred.ingestion.create_target_object_attribute` | private | write | inferred | Create an attribute on a target object |
| `inferred.ingestion.delete_source` | private | destructive | inferred | Delete a data source |
| `inferred.ingestion.enable_connector` | private | integration | inferred | Enable a connector for the account |
| `inferred.ingestion.generate_formula_with_ai` | private | read | inferred | Generate a data preparation formula from a prompt (AI) |
| `inferred.ingestion.get_connector_enabled_status` | private | read | inferred | Check whether a connector is ready |
| `inferred.ingestion.get_connector_specification` | private | read | inferred | Get a connector's configuration form |
| `inferred.ingestion.get_formula_editor_config` | private | read | inferred | Get the formula editor configuration |
| `inferred.ingestion.get_integration` | private | read | inferred | Get a data integration |
| `inferred.ingestion.get_my_ingestion_permissions` | private | read | inferred | Get my permissions for the Data ingestion app |
| `inferred.ingestion.get_source` | private | read | inferred | Get a data source |
| `inferred.ingestion.get_source_sync` | private | read | inferred | Get a data source sync job |
| `inferred.ingestion.list_assignable_attributes` | private | read | inferred | List the attributes a field can be mapped to |
| `inferred.ingestion.list_connectors` | private | read | inferred | List data ingestion connectors |
| `inferred.ingestion.list_integration_streams` | private | read | inferred | List the streams of a data integration |
| `inferred.ingestion.list_integrations` | private | read | inferred | List data integrations |
| `inferred.ingestion.list_source_syncs` | private | read | inferred | List the sync history of a data source |
| `inferred.ingestion.list_sources` | private | read | inferred | List the sources of a data integration |
| `inferred.ingestion.list_sync_destination_errors` | private | read | inferred | List the destination errors of a sync |
| `inferred.ingestion.list_sync_error_samples` | private | read | inferred | List sample records that failed in a sync |
| `inferred.ingestion.list_target_object_associations` | private | read | inferred | List the associations of a target object |
| `inferred.ingestion.list_target_object_attributes` | private | read | inferred | List the attributes of a target object |
| `inferred.ingestion.list_target_object_definitions` | private | read | inferred | List the Brevo objects a source can feed |
| `inferred.ingestion.run_source_sync` | private | write | inferred | Run a data source sync now |
| `inferred.ingestion.test_connector_configuration` | private | integration | inferred | Test a new integration's connection settings |
| `inferred.ingestion.test_integration_configuration` | private | integration | inferred | Test an existing integration's connection settings |
| `inferred.ingestion.update_integration` | private | integration | inferred | Update a data integration |
| `inferred.ingestion.update_source` | private | write | inferred | Update a data source |
| `inferred.ingestion.validate_data_preparations` | private | read | inferred | Validate the data preparation formulas of a source |
| `inferred.marketing_dashboard.get_client_config` | private | read | inferred | Get the dashboard client configuration |
| `inferred.marketing_dashboard.get_client_info` | private | read | inferred | Get the dashboard client information |
| `inferred.marketing_dashboard.get_feature_toggles` | private | read | inferred | Get marketing feature toggles |
| `inferred.onboarding.complete_dashboard_tour` | private | write | inferred | Mark the dashboard tour as completed |
| `inferred.onboarding.dismiss_usage_pricing_alert` | private | write | inferred | Dismiss the usage-pricing alert |
| `inferred.onboarding.get_brand_profile` | private | read | inferred | Get the AI-generated brand profile of the account |
| `inferred.onboarding.get_onboarding_asset_url` | private | read | inferred | Get the download URL of an onboarding resource |
| `inferred.onboarding.get_onboarding_space` | private | read | inferred | Get an onboarding space |
| `inferred.onboarding.get_room_asset_url` | private | read | inferred | Get the download URL of a resource in a shared onboarding room |
| `inferred.onboarding.get_shared_room` | private | read | inferred | Open a shared onboarding room |
| `inferred.onboarding.identify_in_shared_room` | private | write | inferred | Identify myself in a shared onboarding room |
| `inferred.onboarding.list_onboarding_spaces` | private | read | inferred | List my onboarding spaces |
| `inferred.onboarding.list_room_comments` | private | read | inferred | List the comments of a shared onboarding room |
| `inferred.onboarding.post_room_comment` | private | sends_messages | inferred | Post a comment in a shared onboarding room |
| `inferred.onboarding.resolve_room_comment_thread` | private | write | inferred | Resolve or reopen a comment thread |
| `inferred.onboarding.save_attribution_sources` | private | write | inferred | Save how I heard about Brevo |
| `inferred.onboarding.save_onboarding_goal` | private | write | inferred | Save my onboarding goal |
| `inferred.onboarding.set_onboarding_goals` | private | write | inferred | Set the goals of an onboarding space |
| `inferred.onboarding.set_onboarding_task_done` | private | write | inferred | Mark an onboarding task done or not done |
| `inferred.onboarding.set_room_task_done` | private | write | inferred | Mark a task done or not done in a shared onboarding room |
| `inferred.onboarding.set_user_toggle` | private | write | inferred | Set a per-user interface toggle |
| `inferred.plans_billing.add_card` | private | billing | inferred | Add a card as payment method |
| `inferred.plans_billing.add_direct_debit` | private | billing | inferred | Add a direct debit payment method |
| `inferred.plans_billing.add_enterprise_direct_debit` | private | billing | inferred | Add a direct debit payment method for the corporate group |
| `inferred.plans_billing.cancel_plan` | private | billing | inferred | Cancel my plan |
| `inferred.plans_billing.cancel_vertical_subscription` | private | billing | inferred | Cancel one product subscription |
| `inferred.plans_billing.checkout_cart` | private | billing | inferred | Pay for the cart (buy or change plan) |
| `inferred.plans_billing.confirm_addon_downgrade` | private | billing | inferred | Confirm an add-on downgrade |
| `inferred.plans_billing.confirm_cart_downgrade` | private | billing | inferred | Confirm a plan downgrade |
| `inferred.plans_billing.delete_payment_method` | private | billing | inferred | Remove a payment method |
| `inferred.plans_billing.downgrade_to_free` | private | billing | inferred | Downgrade a product to the free plan |
| `inferred.plans_billing.estimate_credit_purchase` | private | read | inferred | Estimate a one-off credit purchase |
| `inferred.plans_billing.estimate_reactivation` | private | read | inferred | Estimate reactivating a cancelled or paused plan |
| `inferred.plans_billing.get_cart` | private | read | inferred | Get the current plan cart |
| `inferred.plans_billing.get_enterprise_credit_balance` | private | read | inferred | Get the credit-note balance of the corporate group |
| `inferred.plans_billing.get_exchange_rate` | private | read | inferred | Get the exchange rate for a currency |
| `inferred.plans_billing.get_unpaid_invoices_cart` | private | read | inferred | Get the cart of unpaid invoices to pay |
| `inferred.plans_billing.list_enterprise_invoices` | private | read | inferred | List invoices of the corporate group |
| `inferred.plans_billing.list_enterprise_payment_methods` | private | read | inferred | List payment methods of the corporate group |
| `inferred.plans_billing.list_initiated_transactions` | private | read | inferred | Check for payments still in progress |
| `inferred.plans_billing.list_prepaid_email_credit_tiers` | private | read | inferred | List prepaid email credit packs |
| `inferred.plans_billing.list_sms_credit_packs` | private | read | inferred | List SMS credit packs |
| `inferred.plans_billing.list_unpaid_invoices` | private | read | inferred | List my unpaid invoices |
| `inferred.plans_billing.list_whatsapp_credit_packs` | private | read | inferred | List WhatsApp credit packs |
| `inferred.plans_billing.pause_plan` | private | billing | inferred | Pause my plan |
| `inferred.plans_billing.pay_unpaid_invoices` | private | billing | inferred | Pay my unpaid invoices |
| `inferred.plans_billing.purchase_non_recurring` | private | billing | inferred | Buy one-off credits (SMS, WhatsApp, prepaid emails) |
| `inferred.plans_billing.select_unpaid_invoices` | private | write | inferred | Choose which unpaid invoices to pay |
| `inferred.plans_billing.set_default_payment_method` | private | billing | inferred | Set my default payment method |
| `inferred.plans_billing.start_paypal_payment_method` | private | billing | inferred | Start adding PayPal as payment method |
| `inferred.plans_billing.submit_card_additional_details` | private | billing | inferred | Submit extra card verification details |
| `inferred.plans_billing.sync_payment_method` | private | billing | inferred | Finish adding a payment method after bank confirmation |
| `inferred.plans_billing.toggle_cart_term` | private | write | inferred | Switch the cart between monthly and yearly billing |
| `inferred.plans_billing.track_upgrade_flow_started` | private | write | inferred | Record that an upgrade flow started |
| `inferred.plans_billing.track_upgrade_plan_selected` | private | write | inferred | Record which plan was selected in the upgrade flow |
| `inferred.plans_billing.update_cart` | private | billing | inferred | Put a plan or add-ons in the cart |
| `inferred.plans_billing.update_enterprise_invoice_po_number` | private | billing | inferred | Add a purchase order number to a corporate invoice |
| `inferred.plans_billing.update_invoice_po_number` | private | billing | inferred | Add a purchase order number to an invoice |
| `inferred.pricing.add_enterprise_card` | private | billing | inferred | Add a card for the corporate group |
| `inferred.pricing.cancel_trial` | private | billing | inferred | Cancel my free trial |
| `inferred.pricing.create_payment_setup_intent` | private | billing | inferred | Create a payment authorization for a saved method |
| `inferred.pricing.delete_enterprise_payment_method` | private | billing | inferred | Remove a payment method of the corporate group |
| `inferred.pricing.download_vban_certificate` | private | read | inferred | Download a virtual bank account certificate |
| `inferred.pricing.estimate_subscription` | private | read | inferred | Estimate the price of a plan with add-ons |
| `inferred.pricing.get_account_statement_export` | private | read | inferred | Check or download an account statement export |
| `inferred.pricing.get_cancellation_context` | private | read | inferred | Get what I would lose by cancelling |
| `inferred.pricing.get_invoice_xml_download_url` | private | read | inferred | Get the XML (e-invoice) download link of an invoice or credit note |
| `inferred.pricing.get_mandate_details` | private | read | inferred | Get the direct debit mandate text for a payment |
| `inferred.pricing.get_onboarding_plan_selection` | private | read | inferred | Get the plan options chosen during sign-up |
| `inferred.pricing.get_pricing_experiments` | private | read | inferred | Get the pricing experiments of my account |
| `inferred.pricing.list_cancellation_reasons` | private | read | inferred | List plan cancellation reasons |
| `inferred.pricing.refund_removed_user_seats` | private | billing | inferred | Downgrade paid user seats after removing users |
| `inferred.pricing.reinstate_plan` | private | billing | inferred | Undo a scheduled plan cancellation |
| `inferred.pricing.request_account_statement_export` | private | write | inferred | Request an account statement export |
| `inferred.pricing.resume_plan` | private | billing | inferred | Resume a paused plan |
| `inferred.pricing.set_billing_currency` | private | billing | inferred | Change my billing currency |
| `inferred.pricing.set_enterprise_default_payment_method` | private | billing | inferred | Set the default payment method of the corporate group |
| `inferred.pricing.start_enterprise_paypal_payment_method` | private | billing | inferred | Start adding PayPal for the corporate group |
| `inferred.pricing.start_razorpay_payment_method` | private | billing | inferred | Start adding a Razorpay payment method |
| `inferred.pricing.submit_enterprise_card_additional_details` | private | billing | inferred | Submit extra card verification details for the corporate group |
| `inferred.pricing.switch_prepaid_credits_to_free` | private | billing | inferred | Switch from prepaid credits to the free plan |
| `inferred.pricing.sync_enterprise_payment_method` | private | billing | inferred | Finish adding a payment method for the corporate group |
| `inferred.pricing.sync_razorpay_payment_method` | private | billing | inferred | Finish adding a Razorpay payment method |
| `inferred.pricing.transfer_billing_entity` | private | billing | inferred | Move my billing to another Brevo entity (country change) |
| `inferred.pricing.update_billing_address` | private | billing | inferred | Update my billing information |
| `inferred.pricing.update_subscription_addons` | private | billing | inferred | Change the add-ons of my subscription |
| `inferred.profile.confirm_phone_change` | private | account_security | inferred | Confirm my new phone number with a code |
| `inferred.profile.create_password` | private | account_security | inferred | Create a password for my login |
| `inferred.profile.enable_phone_two_factor` | private | account_security | inferred | Turn on two-factor authentication with my verified phone |
| `inferred.profile.get_phone_call_status` | private | read | inferred | Get the status of the verification phone call |
| `inferred.profile.request_phone_verification_call` | private | sends_messages | inferred | Get my verification code by phone call |
| `inferred.profile.save_verified_phone` | private | account_security | inferred | Verify and save my phone number |
| `inferred.profile.send_phone_verification_sms` | private | sends_messages | inferred | Send a phone verification code by SMS |
| `inferred.profile.update_password` | private | account_security | inferred | Change my password |
| `inferred.security.check_saml_login_email` | private | read | inferred | Find the SSO sign-in URL for an email |
| `inferred.security.confirm_2fa_recovery_phone_code` | private | account_security | inferred | Confirm the recovery phone number for two-factor authentication |
| `inferred.security.confirm_2fa_sms_code` | private | account_security | inferred | Confirm the SMS code for two-factor authentication |
| `inferred.security.disable_2fa` | private | account_security | inferred | Turn off two-factor authentication |
| `inferred.security.download_saml_file` | private | account_security | inferred | Download a SAML service-provider file |
| `inferred.security.enable_2fa_sms` | private | account_security | inferred | Turn on SMS two-factor authentication |
| `inferred.security.fetch_saml_metadata` | private | account_security | inferred | Import SAML settings from identity-provider metadata |
| `inferred.security.get_oauth_config` | private | account_security | inferred | Get the social sign-in (OAuth) configuration |
| `inferred.security.get_saml_config` | private | account_security | inferred | Get the SAML single sign-on configuration |
| `inferred.security.list_saml_bypass_users` | private | account_security | inferred | List users allowed to bypass SSO |
| `inferred.security.list_trusted_devices` | private | account_security | inferred | List signed-in devices |
| `inferred.security.regenerate_2fa_backup_codes` | private | account_security | inferred | Regenerate two-factor authentication backup codes |
| `inferred.security.request_2fa_phone_call` | private | account_security | inferred | Get the two-factor authentication code by phone call |
| `inferred.security.request_2fa_recovery_phone_code` | private | account_security | inferred | Add a recovery phone number for two-factor authentication |
| `inferred.security.request_2fa_sms_code` | private | account_security | inferred | Start setting up SMS two-factor authentication |
| `inferred.security.revoke_all_devices` | private | account_security | inferred | Sign out all devices |
| `inferred.security.revoke_device` | private | account_security | inferred | Sign out one device |
| `inferred.security.set_2fa_for_members` | private | account_security | inferred | Require or stop requiring two-factor authentication for team members |
| `inferred.security.sign_in` | private | account_security | inferred | Sign in with email and password |
| `inferred.security.toggle_saml` | private | account_security | inferred | Turn SAML single sign-on on or off |
| `inferred.security.update_saml_bypass_users` | private | account_security | inferred | Add or remove users allowed to bypass SSO |
| `inferred.security.update_saml_config` | private | account_security | inferred | Save the SAML single sign-on configuration |
| `inferred.security.verify_saml_config` | private | account_security | inferred | Test the SAML configuration |
| `inferred.senders.add_sender` | private | write | inferred | Add a sender |
| `inferred.senders.check_sender` | private | read | inferred | Check a sender address before saving it |
| `inferred.senders.check_sender_compliance` | private | read | inferred | Check sender compliance of the account |
| `inferred.senders.delete_sender` | private | destructive | inferred | Delete a sender |
| `inferred.senders.disable_email_overload_protection` | private | destructive | inferred | Turn off email overload protection |
| `inferred.senders.get_email_overload_protection` | private | read | inferred | Get email overload protection setting |
| `inferred.senders.get_sender` | private | read | inferred | Get a sender |
| `inferred.senders.list_senders` | private | read | inferred | List senders (Senders page) |
| `inferred.senders.save_email_overload_protection` | private | write | inferred | Turn on or change email overload protection |
| `inferred.senders.send_verification_code` | private | sends_messages | inferred | Send or resend a sender verification code |
| `inferred.senders.update_sender` | private | write | inferred | Update a sender |
| `inferred.senders.verify_sender_with_code` | private | write | inferred | Verify a sender with the code received by email |
| `inferred.users.assign_role_to_invitations` | private | account_security | inferred | Assign a role to several pending invitations |
| `inferred.users.bulk_update_team_memberships` | private | account_security | inferred | Assign users to teams in bulk |
| `inferred.users.cancel_invitation` | private | account_security | inferred | Cancel a pending user invitation |
| `inferred.users.check_team_name` | private | read | inferred | Check whether a team name is already used |
| `inferred.users.create_role` | private | account_security | inferred | Create a role |
| `inferred.users.create_team` | private | account_security | inferred | Create a team |
| `inferred.users.delete_invitation` | private | account_security | inferred | Delete an invited user |
| `inferred.users.delete_role` | private | account_security | inferred | Delete a role |
| `inferred.users.delete_team` | private | destructive | inferred | Delete a team |
| `inferred.users.estimate_user_seat_purchase` | private | read | inferred | Estimate seats needed for a user's permissions |
| `inferred.users.get_invitation_permissions` | private | read | inferred | Get the permissions of a pending invitation |
| `inferred.users.get_role` | private | read | inferred | Get a role and its permissions |
| `inferred.users.get_user_permissions` | private | read | inferred | Get the permissions of an active user |
| `inferred.users.invite_client` | private | account_security | inferred | Invite a client (partner program) |
| `inferred.users.invite_users` | private | account_security | inferred | Invite users to the account |
| `inferred.users.list_available_permissions` | private | read | inferred | List permissions that can be granted to users |
| `inferred.users.list_client_users` | private | account_security | inferred | List client users of the account |
| `inferred.users.list_role_available_permissions` | private | read | inferred | List permissions available for roles |
| `inferred.users.list_roles` | private | read | inferred | List roles (permission sets) |
| `inferred.users.list_teams` | private | read | inferred | List teams |
| `inferred.users.list_teams_of_users` | private | read | inferred | List the teams of given users |
| `inferred.users.list_users_of_teams` | private | read | inferred | List the members of given teams |
| `inferred.users.remove_client` | private | account_security | inferred | Remove a client account (partner program) |
| `inferred.users.resend_invitation` | private | account_security | inferred | Resend a user invitation |
| `inferred.users.revoke_user_access` | private | account_security | inferred | Revoke a user's access to the account |
| `inferred.users.send_agency_program_invite` | private | account_security | inferred | Invite someone to the partner program |
| `inferred.users.set_agency_member_access` | private | account_security | inferred | Allow or block member access to a client account |
| `inferred.users.update_invitation_permissions` | private | account_security | inferred | Change the permissions of a pending invitation |
| `inferred.users.update_role` | private | account_security | inferred | Update a role |
| `inferred.users.update_team` | private | account_security | inferred | Update a team |
| `inferred.users.update_user_permissions` | private | account_security | inferred | Change an active user's permissions |
| `inferred.users.validate_client_email` | private | read | inferred | Check whether a client email is eligible |
| `inferred.users.validate_invitee_emails` | private | read | inferred | Check whether email addresses can be invited |
| `inferred.users.validate_role_permissions` | private | read | inferred | Validate a set of role permissions |
| `api.associate_an_ip_to_sub_accounts` | public | write | documented | Associate an IP to sub-accounts |
| `api.authenticate_domain` | public | write | documented | Authenticate a sender domain |
| `api.change_admin_user_permissions` | public | write | documented | Change admin user permissions |
| `api.create_a_new_group_of_sub_accounts` | public | write | documented | Create a new group of sub-accounts |
| `api.create_a_new_sub_account_under_a_master_account` | public | write | documented | Create a new sub-account under a master account. |
| `api.create_an_api_key_for_a_sub_account` | public | write | documented | Create an API key for a sub-account |
| `api.create_custom_role` | public | write | documented | Create a custom role |
| `api.create_domain` | public | write | documented | Create a new sender domain |
| `api.create_sender` | public | write | documented | Create email sender |
| `api.delete_a_group` | public | destructive | documented | Delete a group |
| `api.delete_a_sub_account` | public | destructive | documented | Delete a sub-account |
| `api.delete_custom_role` | public | destructive | documented | Delete a custom role |
| `api.delete_domain` | public | destructive | documented | Delete a sender domain |
| `api.delete_sender` | public | destructive | documented | Delete a sender |
| `api.delete_sub_account_from_group` | public | write | documented | Delete sub-account from group |
| `api.dissociate_an_ip_to_sub_accounts` | public | write | documented | Dissociate an IP to sub-accounts |
| `api.edit_user_permission` | public | write | documented | Update permission for a user |
| `api.enable_disable_sub_account_application_s` | public | write | documented | Enable/disable sub-account application(s) |
| `api.generate_sso_token_to_access_admin_account` | public | write | documented | Generate SSO token to access admin account |
| `api.generate_sso_token_to_access_sub_account` | public | write | documented | Generate SSO token to access sub-account |
| `api.get_a_group_details` | public | read | documented | GET a group details |
| `api.get_account` | public | read | verified | Get account details |
| `api.get_account_activity` | public | read | documented | Get user activity logs |
| `api.get_corporate_invited_users_list` | public | read | documented | Get the list of all admin users |
| `api.get_corporate_user_permission` | public | read | documented | Check admin user permissions |
| `api.get_custom_role` | public | read | documented | Get a custom role |
| `api.get_custom_roles` | public | read | documented | Get custom roles |
| `api.get_domain_configuration` | public | read | documented | Get a sender domain configuration |
| `api.get_domains` | public | read | verified | Get the list of all sender domains |
| `api.get_invited_users_list` | public | read | documented | Get the list of all your users |
| `api.get_ips` | public | read | documented | Get all the dedicated IPs for your account |
| `api.get_ips_from_sender` | public | read | documented | Get all the dedicated IPs for a specific sender |
| `api.get_senders` | public | read | verified | Get email senders |
| `api.get_sub_account_details` | public | read | documented | Get sub-account details |
| `api.get_sub_account_groups` | public | read | documented | Get the list of groups |
| `api.get_the_details_of_requested_master_account` | public | read | documented | Get the details of requested master account |
| `api.get_the_list_of_all_the_sub_accounts_of_the_master_account` | public | read | documented | Get the list of all the sub-accounts of the master account. |
| `api.get_user_permission` | public | read | documented | Check user permission |
| `api.invite_admin_user` | public | write | documented | Send invitation to an admin user |
| `api.inviteuser` | public | write | documented | Send invitation to user |
| `api.list_of_all_i_ps` | public | read | documented | List of all IPs |
| `api.put_revoke_user_permission` | public | write | documented | Revoke user permission |
| `api.putresendcancelinvitation` | public | write | documented | Resend / Cancel invitation |
| `api.resend_cancel_admin_user_invitation` | public | write | documented | Resend / cancel admin user invitation |
| `api.revoke_an_admin_user` | public | destructive | documented | Revoke an admin user |
| `api.update_a_group_of_sub_accounts` | public | write | documented | Update a group of sub-accounts |
| `api.update_custom_role` | public | write | documented | Update a custom role |
| `api.update_sender` | public | write | documented | Update a sender |
| `api.update_sub_account_plan` | public | write | documented | Update sub-account plan |
| `api.update_sub_accounts_plan` | public | write | documented | Update sub-accounts plan |
| `api.validate_sender_by_o_t_p` | public | write | documented | Validate a sender using OTP |

## Automations (92)

| id | surface | kind | status | name |
|---|---|---|---|---|
| `automations.add_step` | private | write | verified | Add a step to an automation |
| `automations.add_trigger` | private | write | verified | Add an entry trigger to an automation |
| `automations.ai_chat` | private | write | captured | Ask the AI automation builder |
| `automations.assign_workflow_tags` | private | write | inferred | Assign tags to an automation |
| `automations.check_tracker_installed` | private | read | verified | Check whether website tracking is installed |
| `automations.create_custom_workflow` | private | write | verified | Create a blank automation |
| `automations.create_workflow_from_template` | private | write | verified | Create an automation from a template |
| `automations.delete_step` | private | destructive | verified | Delete an automation step |
| `automations.delete_trigger` | private | destructive | verified | Delete an automation trigger |
| `automations.delete_workflow` | private | destructive | verified | Delete an automation |
| `automations.duplicate_step` | private | write | verified | Duplicate an automation step |
| `automations.duplicate_trigger` | private | write | verified | Duplicate an automation trigger |
| `automations.duplicate_workflow` | private | write | verified | Duplicate an automation |
| `automations.get_action_form` | private | read | verified | Get the form definition of an action type |
| `automations.get_activation_status` | private | read | verified | Check whether an automation can be activated |
| `automations.get_ai_state` | private | read | verified | Get the state of an AI automation session |
| `automations.get_automation_contact_usage` | private | read | verified | Get automation contact usage |
| `automations.get_automation_meta` | private | read | verified | Get automation feature flags and privileges |
| `automations.get_automation_ui_options` | private | read | verified | Get automation editor option flags |
| `automations.get_banner_details` | private | read | verified | Get automation page banner details |
| `automations.get_breakdown_by_device` | private | read | verified | Get automation email clicks by device |
| `automations.get_breakdown_by_domain` | private | read | verified | Get automation email report by recipient domain |
| `automations.get_breakdown_by_link` | private | read | verified | Get automation clicks by link |
| `automations.get_breakdown_by_step` | private | read | verified | Get automation report by step |
| `automations.get_channel_performance` | private | read | verified | Get automation performance by channel |
| `automations.get_deferred_emails` | private | read | verified | Get the automation sending backlog |
| `automations.get_goto_mapping` | private | read | verified | Count automations linked to an automation |
| `automations.get_messages_workflow_usage` | private | read | verified | Get which automations use given messages |
| `automations.get_processing_details` | private | read | verified | Get automation engine processing details |
| `automations.get_step_stats` | private | read | verified | Get the contact counts of each automation step |
| `automations.get_trigger_and_action_types` | private | read | verified | List automation trigger, action and condition types |
| `automations.get_trigger_form` | private | read | verified | Get the form definition of a trigger type |
| `automations.get_unsubscribes_report` | private | read | verified | Get automation unsubscribes and spam complaints |
| `automations.get_workflow` | private | read | verified | Get an automation (triggers and steps) |
| `automations.get_workflow_audience` | private | read | verified | Get the audience settings of an automation |
| `automations.get_workflow_description` | private | read | verified | Get the readable description of an automation |
| `automations.list_active_contacts` | private | read | verified | List contacts currently in automations |
| `automations.list_ai_sessions` | private | read | verified | List AI automation assistant sessions |
| `automations.list_all_steps` | private | read | verified | List every automation with its steps |
| `automations.list_automation_messages` | private | read | verified | List messages used in automations |
| `automations.list_category_events` | private | read | verified | List event names of an event-log category |
| `automations.list_contact_attributes` | private | read | verified | List contact attributes for automation steps |
| `automations.list_event_log_categories` | private | read | verified | List event log categories |
| `automations.list_scenario_logs` | private | read | verified | List automation logs (events per contact) |
| `automations.list_unified_events` | private | read | verified | List events usable as automation triggers |
| `automations.list_workflow_names` | private | read | verified | List automation names for filters |
| `automations.list_workflow_steps` | private | read | verified | List the steps of automations (report filter) |
| `automations.list_workflow_templates` | private | read | verified | List automation templates |
| `automations.list_workflows` | private | read | verified | List automations |
| `automations.pause_step` | private | write | verified | Deactivate or reactivate an automation step |
| `automations.rename_workflow` | private | write | verified | Rename an automation |
| `automations.save_audience_settings` | private | write | verified | Save entry and exit settings of an automation |
| `automations.search_event_logs` | private | read | verified | Search the event log |
| `automations.search_test_contacts` | private | read | verified | Search contacts for an automation test |
| `automations.set_workflow_status` | private | write | verified | Activate, pause or resume an automation |
| `automations.test_workflow_messages` | private | sends_messages | verified | Test the messages of an automation |
| `automations.update_contact_attribute_step` | private | write | verified | Configure an update-contact-attribute step |
| `automations.update_delay_step` | private | write | verified | Set the wait time of a delay step |
| `automations.update_send_email_step` | private | write | verified | Configure a send-email step |
| `automations.update_trigger` | private | write | verified | Configure an automation trigger |
| `inferred.automations.activate_automation_app` | private | write | inferred | Activate the Automation app for the account |
| `inferred.automations.check_sender_status` | private | read | inferred | Check the validation status of a sender |
| `inferred.automations.create_automation_email_template` | private | write | inferred | Create an email template for an automation step |
| `inferred.automations.create_prebuilt_automation_email_template` | private | write | inferred | Create an email template for a step of a prebuilt automation |
| `inferred.automations.create_workflow_with_ai` | private | write | inferred | Generate an automation with AI from a prompt |
| `inferred.automations.deactivate_integration_workflow` | private | integration | inferred | Deactivate an integration workflow |
| `inferred.automations.delete_classic_workflow` | private | destructive | inferred | Delete a classic-editor automation |
| `inferred.automations.delete_integration_workflow` | private | destructive | inferred | Delete an integration workflow |
| `inferred.automations.disable_deferred_notification` | private | write | inferred | Dismiss the deferred contacts notification |
| `inferred.automations.dismiss_shared_audience_settings` | private | write | inferred | Dismiss the shared audience settings notice of an automation |
| `inferred.automations.get_ecommerce_onboarding_activation` | private | read | inferred | Get the status of an ecommerce onboarding automation activation |
| `inferred.automations.get_workflow_info` | private | read | inferred | Get the names of automations by id |
| `inferred.automations.list_incomplete_migrations` | private | read | inferred | List automations with an incomplete migration |
| `inferred.automations.move_step` | private | write | inferred | Move a step inside an automation |
| `inferred.automations.notify_feature_interest` | private | write | inferred | Ask to be notified about a coming-soon automation feature |
| `inferred.automations.remove_contact_from_workflow` | private | destructive | inferred | Remove a contact from an automation |
| `inferred.automations.rename_step` | private | write | inferred | Rename a step of an automation |
| `inferred.automations.send_ai_workflow_feedback` | private | write | inferred | Rate an AI-generated automation |
| `inferred.automations.send_workflow_event` | private | write | captured | Record an automation usage event |
| `inferred.automations.set_email_step_unsubscribe_form` | private | write | inferred | Set the unsubscribe page of an automation email |
| `inferred.automations.swap_branch_steps` | private | write | inferred | Swap the branches of a condition step |
| `inferred.automations.undo_deleted_step` | private | write | inferred | Restore a deleted step or trigger |
| `inferred.automations.update_classic_workflow` | private | write | inferred | Update a classic-editor automation |
| `api.create_workflow` | public | write | documented | Create an automation workflow |
| `api.get_automation_catalog` | public | read | verified | List automation trigger and step types |
| `api.get_automation_step_schema` | public | read | verified | Get the fields of a trigger or step type |
| `api.get_workflow` | public | read | verified | Get an automation workflow |
| `api.get_workflow_metrics` | public | read | verified | Get the metrics of an automation workflow |
| `api.list_workflows` | public | read | verified | List automation workflows |
| `api.update_workflow` | public | write | documented | Update an automation workflow |
| `api.update_workflow_status` | public | write | documented | Update the status of an automation workflow |
| `api.validate_workflow` | public | write | verified | Validate an automation workflow |

## Contacts (186)

| id | surface | kind | status | name |
|---|---|---|---|---|
| `contacts.activate_consent_groups` | private | write | inferred | Activate consent groups |
| `contacts.add_contact_note` | private | write | verified | Add a note to a contact |
| `contacts.add_contacts_to_consent_group` | private | write | inferred | Add contacts to a consent group (bulk) |
| `contacts.assign_contact_owner` | private | write | verified | Assign an owner to contacts |
| `contacts.block_transactional_emails` | private | write | verified | Block transactional emails to a contact |
| `contacts.blocklist_contact` | private | write | verified | Blocklist a contact from email campaigns |
| `contacts.bulk_add_contacts_to_lists` | private | write | verified | Add several contacts to lists |
| `contacts.bulk_blocklist_contacts` | private | write | verified | Blocklist several contacts from email campaigns |
| `contacts.bulk_delete_contacts` | private | destructive | verified | Delete several contacts |
| `contacts.bulk_update_attribute` | private | write | verified | Set an attribute value on several contacts |
| `contacts.cancel_import` | private | write | captured | Cancel a staged contact import |
| `contacts.check_daily_export_limit` | private | read | verified | Check the daily export limit |
| `contacts.check_duplicate_contact` | private | read | verified | Check whether a contact already exists |
| `contacts.configure_listing_columns` | private | write | verified | Customize contacts table columns |
| `contacts.copy_sms_to_whatsapp` | private | write | inferred | Copy SMS numbers to the WhatsApp field (bulk) |
| `contacts.count_contacts` | private | read | verified | Count contacts |
| `contacts.create_attribute` | private | write | verified | Create a contact attribute |
| `contacts.create_calculated_attribute` | private | write | verified | Create a calculated attribute |
| `contacts.create_contact` | private | write | verified | Create a contact |
| `contacts.create_contact_task` | private | write | inferred | Create a task on a contact |
| `contacts.create_transactional_attribute` | private | write | verified | Create a transactional attribute |
| `contacts.delete_attribute` | private | destructive | verified | Delete a contact attribute |
| `contacts.delete_calculated_attribute` | private | destructive | verified | Delete a calculated attribute |
| `contacts.delete_contact` | private | destructive | verified | Delete a contact |
| `contacts.delete_contact_note` | private | destructive | verified | Delete a contact note |
| `contacts.delete_transactional_attribute` | private | destructive | verified | Delete a transactional attribute |
| `contacts.export_contacts` | private | sends_messages | verified | Export contacts to CSV |
| `contacts.filter_contacts` | private | read | verified | Filter contacts by attribute |
| `contacts.get_attribute_settings_token` | private | read | verified | Get the legacy attributes page (token and attribute lists) |
| `contacts.get_calculated_attribute_process` | private | read | verified | Get a calculated attribute computation status |
| `contacts.get_consent_groups_status` | private | read | verified | Get consent groups feature status |
| `contacts.get_contact` | private | read | verified | Get a contact's details |
| `contacts.get_contact_header` | private | read | verified | Get a contact's header summary |
| `contacts.get_contact_settings` | private | read | verified | Get contacts app settings |
| `contacts.get_contact_transactional_senders` | private | read | verified | Get a contact's transactional sender block status |
| `contacts.get_export_preferences` | private | read | verified | Get saved contact export settings |
| `contacts.get_import_export_status` | private | read | verified | Get running contact import/export processes |
| `contacts.get_listing_columns` | private | read | verified | Get the contact table columns |
| `contacts.get_lists_by_ids` | private | read | verified | Get list names for list ids |
| `contacts.get_pixel_tracking_consent` | private | read | verified | Get pixel tracking consent settings |
| `contacts.get_scores_settings` | private | read | verified | List contact scores settings |
| `contacts.get_sms_subscriber_count` | private | read | verified | Count SMS subscribers |
| `contacts.get_unengaged_definition` | private | read | verified | Get the unengaged contacts definition |
| `contacts.import_contacts` | private | write | inferred | Confirm a contact import |
| `contacts.list_blocklisted_contacts` | private | read | verified | List contacts blocklisted from email campaigns |
| `contacts.list_contact_activities` | private | read | verified | List a contact's activity timeline |
| `contacts.list_contact_attributes` | private | read | verified | List contact attributes |
| `contacts.list_contact_list_options` | private | read | verified | List folders and lists for contact assignment |
| `contacts.list_contact_timeline_filters` | private | read | verified | List contact history filter options |
| `contacts.list_contact_visited_pages` | private | read | verified | List web pages a contact visited |
| `contacts.list_contacts` | private | read | verified | List contacts |
| `contacts.list_process_notifications` | private | read | verified | List contact import/export notifications |
| `contacts.reset_unengaged_definition` | private | write | verified | Restore the default unengaged contacts definition |
| `contacts.save_export_preferences` | private | write | verified | Save contact export settings |
| `contacts.search_contacts` | private | read | verified | Search contacts |
| `contacts.set_last_location_sync` | private | write | verified | Turn last detected location tracking on or off |
| `contacts.set_pixel_tracking_consent` | private | write | verified | Set pixel tracking consent per contact |
| `contacts.start_paste_import` | private | write | verified | Stage a copy-paste contact import |
| `contacts.toggle_apple_mpp_opens` | private | write | verified | Toggle Apple MPP opens in segments |
| `contacts.unblock_transactional_emails` | private | write | verified | Unblock transactional emails to a contact |
| `contacts.unblocklist_contact` | private | write | verified | Resubscribe a blocklisted contact to email campaigns |
| `contacts.update_attribute` | private | write | verified | Edit a contact attribute's categories |
| `contacts.update_calculated_attribute` | private | write | verified | Update a calculated attribute |
| `contacts.update_contact` | private | write | verified | Update a contact |
| `contacts.update_contact_lists` | private | write | verified | Add or remove a contact from lists |
| `contacts.update_contact_note` | private | write | verified | Edit or pin a contact note |
| `contacts.update_score_period` | private | write | inferred | Change a score calculation window |
| `contacts.update_unengaged_definition` | private | write | verified | Change the unengaged contacts definition |
| `contacts.upload_import_file` | private | write | verified | Upload a contact import file |
| `contacts.validate_paste_import` | private | read | verified | Check pasted contact data |
| `inferred.contacts.add_attribute_during_import` | private | write | inferred | Create a contact attribute from the import mapping step |
| `inferred.contacts.bulk_copy_sms_to_whatsapp` | private | write | inferred | Copy SMS numbers to the WhatsApp attribute in bulk |
| `inferred.contacts.check_consent_group_dependencies` | private | read | inferred | Check whether consent groups are used by campaigns or automations |
| `inferred.contacts.count_contact_loyalty_records` | private | read | inferred | Count the loyalty records associated with a contact |
| `inferred.contacts.count_contacts_cached_legacy` | private | read | inferred | Get the cached contact count for a filter (legacy endpoint) |
| `inferred.contacts.count_contacts_legacy` | private | read | inferred | Count contacts matching a filter (legacy endpoint) |
| `inferred.contacts.create_calculated_value` | private | write | inferred | Create a calculated value |
| `inferred.contacts.create_calculated_value_from_template` | private | write | inferred | Create a calculated value from a template |
| `inferred.contacts.create_consent_group` | private | write | inferred | Create a consent group |
| `inferred.contacts.create_contact_column_preferences` | private | write | captured | Save the columns shown in the contacts table (first time) |
| `inferred.contacts.create_contact_export_preferences` | private | write | inferred | Save contact export preferences (first time) |
| `inferred.contacts.create_contact_transaction` | private | write | inferred | Add a transaction to a contact |
| `inferred.contacts.create_settings_calculated_value` | private | write | inferred | Create a calculated value |
| `inferred.contacts.create_tag` | private | write | inferred | Create a new contact tag |
| `inferred.contacts.create_view` | private | write | inferred | Create a saved view of the contact listing |
| `inferred.contacts.delete_calculated_value` | private | destructive | inferred | Delete a calculated value |
| `inferred.contacts.delete_consent_group` | private | destructive | inferred | Delete a consent group |
| `inferred.contacts.delete_contact_transactions` | private | destructive | inferred | Delete transactions of a contact |
| `inferred.contacts.delete_default_consent_groups` | private | destructive | inferred | Delete the default consent groups |
| `inferred.contacts.delete_settings_calculated_value` | private | destructive | inferred | Delete a calculated value |
| `inferred.contacts.delete_view` | private | destructive | inferred | Delete a saved view of the contact listing |
| `inferred.contacts.format_import_phone_numbers` | private | read | inferred | Format phone numbers of an import column |
| `inferred.contacts.generate_calculated_value_code` | private | write | inferred | Generate the code of a calculated value with AI |
| `inferred.contacts.generate_calculated_value_code_stream` | private | write | inferred | Generate a calculated value with AI (streaming) |
| `inferred.contacts.get_attribute_grouping_preferences` | private | read | inferred | Get the attribute groups of the contact details page |
| `inferred.contacts.get_calculated_value_sample_contacts` | private | read | inferred | Get sample contacts to test a calculated value |
| `inferred.contacts.get_contact_column_preferences` | private | read | replayed | Get the columns shown in the contacts table |
| `inferred.contacts.get_contact_count_per_channel` | private | read | inferred | Get contact counts per channel |
| `inferred.contacts.get_contact_export_preferences` | private | read | inferred | Get the saved contact export preferences |
| `inferred.contacts.get_contact_loyalty_records` | private | read | inferred | Get the loyalty records associated with a contact |
| `inferred.contacts.hide_view_tab` | private | write | inferred | Hide a saved view tab |
| `inferred.contacts.list_all_views` | private | read | inferred | List all saved views of the contact listing |
| `inferred.contacts.list_calculated_value_templates` | private | read | inferred | List calculated value templates |
| `inferred.contacts.list_calculated_values` | private | read | inferred | List calculated values (computed contact attributes) |
| `inferred.contacts.list_contact_transactions` | private | read | inferred | List the transactions of a contact |
| `inferred.contacts.list_settings_calculated_values` | private | read | inferred | List calculated values |
| `inferred.contacts.query_contacts_legacy` | private | read | inferred | List contacts matching a filter (legacy endpoint) |
| `inferred.contacts.resubscribe_contact_to_list` | private | write | inferred | Resubscribe a contact to a list |
| `inferred.contacts.retry_calculated_value_initialization` | private | write | inferred | Retry the initialisation of a calculated value |
| `inferred.contacts.revert_or_continue_large_import` | private | destructive | inferred | Revert or continue a large contact import |
| `inferred.contacts.save_default_unengaged_filter` | private | write | inferred | Save the default 'unengaged contacts' definition |
| `inferred.contacts.show_view_tab` | private | write | inferred | Show a saved view as a tab |
| `inferred.contacts.suggest_import_mapping` | private | read | inferred | Suggest a column mapping for pasted import data |
| `inferred.contacts.suggest_import_mapping_from_file` | private | read | inferred | Suggest a column mapping for an import file |
| `inferred.contacts.test_calculated_value_code` | private | read | inferred | Test-run the code of a calculated value |
| `inferred.contacts.update_attribute_migration_status` | private | write | captured | Mark contact preferences as migrated to the new storage |
| `inferred.contacts.update_consent_group` | private | write | inferred | Edit a consent group |
| `inferred.contacts.update_consent_groups_settings` | private | write | inferred | Turn consent groups on or off |
| `inferred.contacts.update_contact_column_preferences` | private | write | inferred | Change the columns shown in the contacts table |
| `inferred.contacts.update_contact_export_preferences` | private | write | inferred | Change the saved contact export preferences |
| `inferred.contacts.update_contact_transaction` | private | write | inferred | Edit a transaction of a contact |
| `inferred.contacts.update_settings_calculated_value` | private | write | inferred | Update a calculated value |
| `inferred.contacts.update_view` | private | write | inferred | Update a saved view of the contact listing |
| `inferred.contacts.upload_contact_file` | private | write | inferred | Attach a file to a contact |
| `inferred.objects.associate_records` | private | write | inferred | Link a record to another object record |
| `inferred.objects.batch_delete_object_records` | private | destructive | inferred | Delete records of an object type |
| `inferred.objects.confirm_object_records_import` | private | write | inferred | Confirm the import of object records |
| `inferred.objects.count_object_records` | private | read | inferred | Count the records of an object type |
| `inferred.objects.create_object_association` | private | write | inferred | Create an association between two object types |
| `inferred.objects.create_object_attribute` | private | write | inferred | Add an attribute to an object type |
| `inferred.objects.create_object_type` | private | write | inferred | Create a custom object type |
| `inferred.objects.delete_object_association` | private | destructive | inferred | Delete an association between two object types |
| `inferred.objects.delete_object_attribute` | private | destructive | inferred | Delete an attribute of an object type |
| `inferred.objects.delete_object_type` | private | destructive | inferred | Delete a custom object type |
| `inferred.objects.get_attribute_visibility` | private | read | inferred | Get which object attributes are shown in the listing |
| `inferred.objects.get_record_with_associations` | private | read | inferred | Get a deal or company with its associated object records |
| `inferred.objects.list_object_associations` | private | read | inferred | List the associations of an object type |
| `inferred.objects.list_object_attributes` | private | read | inferred | List the attributes of an object type |
| `inferred.objects.list_object_records` | private | read | inferred | List the records of an object type |
| `inferred.objects.list_object_types` | private | read | inferred | List object types (custom objects) |
| `inferred.objects.remove_record_association` | private | destructive | inferred | Unlink a record from another object record |
| `inferred.objects.save_organization_metadata` | private | write | inferred | Save the object-setup answers of the organization |
| `inferred.objects.set_attribute_visibility` | private | write | inferred | Choose which object attributes are shown in the listing |
| `inferred.objects.update_object_attribute` | private | write | inferred | Edit an attribute of an object type |
| `inferred.objects.update_object_type` | private | write | inferred | Edit a custom object type |
| `inferred.objects.upload_object_records_csv` | private | write | inferred | Upload a CSV of object records |
| `inferred.objects.upsert_object_records` | private | write | inferred | Create or update a record of an object type |
| `inferred.scores.update_score_settings` | private | write | inferred | Update a contact score's settings |
| `api.add_contact_to_list` | public | write | verified | Add existing contacts to a list |
| `api.create_attribute` | public | write | verified | Create contact attribute |
| `api.create_batch_events` | public | write | verified | Create events in batch |
| `api.create_consent_group` | public | write | documented | Create a consent group |
| `api.create_contact` | public | write | verified | Create a contact |
| `api.create_doi_contact` | public | write | documented | Create Contact via DOI (Double-Opt-In) Flow |
| `api.create_event` | public | write | verified | Create an event |
| `api.create_folder` | public | write | verified | Create a folder |
| `api.create_list` | public | write | verified | Create a list |
| `api.delete_attribute` | public | destructive | verified | Delete an attribute |
| `api.delete_consent_group` | public | destructive | documented | Delete a consent group |
| `api.delete_contact` | public | destructive | verified | Delete a contact |
| `api.delete_folder` | public | destructive | verified | Delete a folder (and all its lists) |
| `api.delete_list` | public | destructive | verified | Delete a list |
| `api.delete_multi_attribute_options` | public | destructive | verified | Delete a multiple-choice attribute option |
| `api.get_attributes` | public | read | verified | List all attributes |
| `api.get_consent_group` | public | read | documented | Get a consent group |
| `api.get_consent_groups` | public | read | documented | List all consent groups |
| `api.get_contact_info` | public | read | verified | Get a contact's details |
| `api.get_contact_stats` | public | read | verified | Get email campaigns' statistics for a contact |
| `api.get_contacts` | public | read | verified | Get all the contacts |
| `api.get_contacts_from_list` | public | read | verified | Get contacts in a list |
| `api.get_events` | public | read | verified | Get events |
| `api.get_folder` | public | read | verified | Returns a folder's details |
| `api.get_folder_lists` | public | read | verified | Get lists in a folder |
| `api.get_folders` | public | read | verified | Get all folders |
| `api.get_list` | public | read | verified | Get a list's details |
| `api.get_lists` | public | read | verified | Get all the lists |
| `api.get_segments` | public | read | verified | Get all the segments |
| `api.import_contacts` | public | write | verified | Import contacts |
| `api.remove_contact_from_list` | public | write | verified | Delete a contact from a list |
| `api.request_contact_export` | public | write | verified | Export contacts |
| `api.update_attribute` | public | write | verified | Update contact attribute |
| `api.update_batch_contacts` | public | write | verified | Update multiple contacts |
| `api.update_consent_group` | public | write | documented | Update a consent group |
| `api.update_contact` | public | write | verified | Update a contact |
| `api.update_folder` | public | write | verified | Update a folder |
| `api.update_list` | public | write | verified | Update a list |

## Conversations (17)

| id | surface | kind | status | name |
|---|---|---|---|---|
| `conversations.create_agent_group` | private | write | inferred | Create an agent group |
| `conversations.create_saved_reply` | private | write | inferred | Create a saved reply |
| `conversations.get_chat_stats` | private | read | verified | Get chat statistics |
| `conversations.get_conversation` | private | read | verified | Open a conversation |
| `conversations.get_conversation_history` | private | read | verified | Get older messages of a conversation |
| `conversations.get_inbox_counts` | private | read | verified | Get inbox counters |
| `conversations.get_session_jwt` | private | read | verified | Get the Conversations session token |
| `conversations.get_settings` | private | read | verified | Get Conversations account settings |
| `conversations.list_agents` | private | read | verified | List chat agents |
| `conversations.list_conversations` | private | read | verified | List conversations in an inbox view |
| `conversations.list_saved_replies` | private | read | verified | List saved replies |
| `conversations.mark_conversation_read` | private | write | verified | Mark a conversation as read |
| `conversations.set_visitor_reply_emails` | private | write | verified | Choose what is emailed to visitors |
| `conversations.start_trial_if_eligible` | private | write | replayed | Start the Conversations trial if eligible |
| `conversations.update_agent_profile` | private | write | verified | Update my agent title |
| `conversations.update_support_languages` | private | write | captured | Set the chat support languages |
| `conversations.update_widget_color` | private | write | verified | Set the chat widget colours |

## Conversations, meetings and phone (85)

| id | surface | kind | status | name |
|---|---|---|---|---|
| `inferred.calendar_sync.disconnect_google_connection` | private | destructive | inferred | Disconnect Google Calendar sync |
| `inferred.calendar_sync.get_google_connection` | private | read | inferred | Get the Google Calendar sync connection |
| `inferred.calendar_sync.set_calendar_sync_enabled` | private | write | inferred | Turn sync on or off for one Google calendar |
| `inferred.calendar_sync.start_google_connection` | private | integration | inferred | Connect Google Calendar for calendar sync |
| `inferred.meetings.add_meeting_guests` | private | sends_messages | inferred | Add guests to a booked meeting |
| `inferred.meetings.archive_meeting` | private | destructive | inferred | Delete a past or canceled meeting from the list |
| `inferred.meetings.check_booking_link_available` | private | read | inferred | Check if a booking link is available |
| `inferred.meetings.check_meeting_can_be_rescheduled` | private | read | inferred | Check if a meeting can be rescheduled |
| `inferred.meetings.check_team_booking_link_available` | private | read | inferred | Check if a team booking link is available |
| `inferred.meetings.create_unavailability` | private | write | inferred | Block a time slot in my calendar |
| `inferred.meetings.delete_legal_documents` | private | destructive | inferred | Remove the booking page legal documents |
| `inferred.meetings.delete_unavailability` | private | destructive | inferred | Delete a blocked time slot |
| `inferred.meetings.disconnect_google_calendar` | private | destructive | inferred | Disconnect a Google calendar from Meetings |
| `inferred.meetings.disconnect_microsoft_calendar` | private | destructive | inferred | Disconnect the Outlook calendar from Meetings |
| `inferred.meetings.disconnect_sales_google_calendar` | private | destructive | inferred | Disconnect Google Calendar from Sales |
| `inferred.meetings.disconnect_stripe` | private | destructive | inferred | Disconnect Stripe from Meetings |
| `inferred.meetings.disconnect_zoom` | private | destructive | inferred | Disconnect Zoom from Meetings |
| `inferred.meetings.get_google_main_calendar` | private | read | inferred | Get the connected Google calendar |
| `inferred.meetings.get_google_secondary_calendars` | private | read | inferred | Get the secondary Google calendars |
| `inferred.meetings.get_legal_documents` | private | read | inferred | Get the booking page legal documents |
| `inferred.meetings.get_meeting` | private | read | inferred | Get one booked meeting |
| `inferred.meetings.get_meeting_recordings` | private | read | inferred | Get the recordings of a meeting |
| `inferred.meetings.get_reschedule_availability` | private | read | inferred | Get the slots available to reschedule a meeting |
| `inferred.meetings.get_sales_google_calendar` | private | read | inferred | Get the Google Calendar linked to Sales |
| `inferred.meetings.list_cancellation_policies` | private | read | inferred | List cancellation policy options |
| `inferred.meetings.list_date_specific_availability` | private | read | inferred | List date-specific availability |
| `inferred.meetings.list_meeting_type_members` | private | read | inferred | List the team members of a meeting type |
| `inferred.meetings.list_payment_currencies` | private | read | inferred | List currencies for paid meetings |
| `inferred.meetings.list_payment_taxes` | private | read | inferred | List tax options for paid meetings |
| `inferred.meetings.reorder_meeting_types` | private | write | inferred | Reorder meeting types |
| `inferred.meetings.reschedule_meeting` | private | sends_messages | inferred | Reschedule a booked meeting |
| `inferred.meetings.set_meeting_recording` | private | write | inferred | Turn recording on or off for a meeting |
| `inferred.meetings.start_google_calendar_connection` | private | integration | inferred | Connect a Google calendar to Meetings |
| `inferred.meetings.start_microsoft_calendar_connection` | private | integration | inferred | Connect an Outlook calendar to Meetings |
| `inferred.meetings.start_sales_google_calendar_connection` | private | integration | inferred | Connect Google Calendar to Sales |
| `inferred.meetings.start_stripe_connection` | private | integration | inferred | Connect Stripe to take payments for meetings |
| `inferred.meetings.start_zoom_connection` | private | integration | inferred | Connect Zoom to Meetings |
| `inferred.meetings.track_dashboard_event` | private | write | inferred | Log a Meetings usage event |
| `inferred.meetings.update_date_specific_availability` | private | write | inferred | Set date-specific availability |
| `inferred.meetings.update_google_subcalendars` | private | write | inferred | Choose which Google sub-calendars block availability |
| `inferred.meetings.update_legal_documents` | private | write | inferred | Set the booking page legal documents |
| `inferred.meetings.update_meeting_type_availability` | private | write | inferred | Update the availability of one meeting type |
| `inferred.meetings.update_reminder_settings` | private | write | inferred | Update meeting reminder and confirmation email settings |
| `inferred.meetings.update_unavailability` | private | write | inferred | Edit a blocked time slot |
| `inferred.meetings.upload_booking_page_avatar` | private | write | inferred | Upload the booking page profile picture |
| `inferred.meetings.upload_booking_page_favicon` | private | write | inferred | Upload the booking page favicon |
| `inferred.meetings.upload_booking_page_logo` | private | write | inferred | Upload the booking page logo |
| `inferred.phone.buy_phone_number` | private | billing | inferred | Buy a phone number |
| `inferred.phone.create_provisioning_bundle` | private | write | inferred | Start the regulatory verification for a country |
| `inferred.phone.delete_calls` | private | destructive | inferred | Delete calls from the call history |
| `inferred.phone.delete_phone_line` | private | destructive | inferred | Delete a phone number |
| `inferred.phone.delete_provisioning_bundle` | private | destructive | inferred | Delete a rejected regulatory bundle |
| `inferred.phone.download_call_recording` | private | read | inferred | Download the recording of a call |
| `inferred.phone.export_call_history` | private | read | inferred | Export call history to CSV |
| `inferred.phone.export_calls_report` | private | read | inferred | Export the calls report |
| `inferred.phone.generate_call_transcript` | private | write | inferred | Generate the transcript and summary of a call |
| `inferred.phone.get_call` | private | read | inferred | Get the details of a call |
| `inferred.phone.get_calls_report` | private | read | replayed | Get the calls report |
| `inferred.phone.get_credits` | private | read | inferred | Get the phone credit balance |
| `inferred.phone.get_csrf_token` | private | read | inferred | Get a CSRF token for a protected phone action |
| `inferred.phone.get_phone_line` | private | read | inferred | Get a phone line |
| `inferred.phone.get_phone_line_documents` | private | read | inferred | Get the regulatory documents of a phone line |
| `inferred.phone.get_provisioning_bundle` | private | read | inferred | Get the regulatory bundle of the organisation |
| `inferred.phone.hide_trial_ended_notice` | private | write | inferred | Dismiss the phone trial ended notice |
| `inferred.phone.list_call_history` | private | read | inferred | List call history |
| `inferred.phone.list_call_history_phone_lines` | private | read | inferred | List the phone lines appearing in call history |
| `inferred.phone.list_call_history_users` | private | read | inferred | List the users appearing in call history |
| `inferred.phone.list_phone_lines` | private | read | replayed | List phone lines |
| `inferred.phone.list_provisioning_countries` | private | read | inferred | List the countries where phone numbers can be ordered |
| `inferred.phone.list_report_phone_lines` | private | read | inferred | List the phone lines available in the calls report |
| `inferred.phone.list_report_users` | private | read | inferred | List the users available in the calls report |
| `inferred.phone.list_team_members` | private | read | inferred | List the users who can be assigned to phone lines |
| `inferred.phone.search_available_phone_numbers` | private | read | inferred | Search phone numbers available to buy |
| `inferred.phone.update_phone_line` | private | write | inferred | Update a phone line |
| `inferred.phone.update_phone_line_documents` | private | write | inferred | Submit regulatory documents for a phone line |
| `api.delete_a_message_sent_by_an_agent` | public | destructive | documented | Delete a message sent by an agent |
| `api.delete_an_automated_message` | public | destructive | documented | Delete an automated message |
| `api.get_a_message` | public | read | documented | Get a message |
| `api.get_an_automated_message` | public | read | documented | Get an automated message |
| `api.send_a_message_as_an_agent` | public | sends_messages | documented | Send a message as an agent |
| `api.send_an_automated_message_to_a_visitor` | public | sends_messages | documented | Send an automated message to a visitor |
| `api.set_visitor_group_assignment` | public | write | documented | Set visitor group assignment |
| `api.sets_agents_status_to_online_for23_minutes` | public | write | documented | Sets agent's status to online for 2-3 minutes |
| `api.update_a_message_sent_by_an_agent` | public | write | documented | Update a message sent by an agent |
| `api.update_an_automated_message` | public | write | documented | Update an automated message |

## Ecommerce, payments, loyalty & analytics (33)

| id | surface | kind | status | name |
|---|---|---|---|---|
| `commerce_analytics.add_home_widget` | private | write | replayed | Add a widget to the home dashboard |
| `commerce_analytics.create_conversion_goal` | private | write | inferred | Create a conversion goal |
| `commerce_analytics.create_coupon_collection` | private | write | inferred | Create a coupon collection |
| `commerce_analytics.create_loyalty_program` | private | write | inferred | Create a loyalty program |
| `commerce_analytics.detect_store` | private | read | verified | Detect the account's online store platform |
| `commerce_analytics.export_sms_statistics_csv` | private | read | verified | Export SMS campaign statistics (CSV) |
| `commerce_analytics.get_analytics_studio_account` | private | read | verified | Get Analytics Studio plan status |
| `commerce_analytics.get_conversions_config` | private | read | verified | Get conversions plan configuration |
| `commerce_analytics.get_deliverability_score_days` | private | read | verified | Get email deliverability score by day |
| `commerce_analytics.get_deliverability_score_history` | private | read | verified | Get email deliverability score history |
| `commerce_analytics.get_ecommerce_dashboard` | private | read | inferred | Get ecommerce performance dashboard |
| `commerce_analytics.get_ecommerce_onboarding` | private | read | verified | Get ecommerce onboarding state |
| `commerce_analytics.get_ecommerce_settings` | private | read | verified | Get ecommerce app settings |
| `commerce_analytics.get_feature_gates` | private | read | verified | Get which sidebar features are plan-gated |
| `commerce_analytics.get_home_campaign_status` | private | read | verified | Check whether a campaign is scheduled |
| `commerce_analytics.get_home_contacts_summary` | private | read | verified | Get contacts summary for the home dashboard |
| `commerce_analytics.get_home_dashboard_info` | private | read | verified | Get home dashboard account summary |
| `commerce_analytics.get_home_transactional_summary` | private | read | verified | Get transactional email summary for the home dashboard |
| `commerce_analytics.get_loyalty_permissions` | private | read | verified | Get my loyalty permissions |
| `commerce_analytics.get_missions_organization` | private | read | verified | Get Missions (AI sales agent) status |
| `commerce_analytics.get_payments_account` | private | read | verified | Get Brevo Payments account status |
| `commerce_analytics.list_calendar_event_dates` | private | read | verified | List days with planned events in the home calendar |
| `commerce_analytics.list_calendar_events` | private | read | verified | List planned events for a day in the home calendar |
| `commerce_analytics.list_conversion_goals` | private | read | inferred | List conversion goals |
| `commerce_analytics.list_coupon_collections` | private | read | inferred | List coupon collections |
| `commerce_analytics.list_home_widget_catalog` | private | read | verified | List available home dashboard widgets |
| `commerce_analytics.list_home_widgets` | private | read | verified | List the widgets on my home dashboard |
| `commerce_analytics.list_loyalty_programs` | private | read | verified | List loyalty programs |
| `commerce_analytics.list_orders` | private | read | inferred | List ecommerce orders |
| `commerce_analytics.list_products_performance` | private | read | inferred | List product performance |
| `commerce_analytics.list_store_plugins` | private | read | verified | List ecommerce store plugins |
| `commerce_analytics.list_wallet_passes` | private | read | inferred | List wallet passes |
| `commerce_analytics.remove_home_widget` | private | write | replayed | Remove a widget from the home dashboard |

## Ecommerce, payments, loyalty, analytics (279)

| id | surface | kind | status | name |
|---|---|---|---|---|
| `inferred.ads.analyze_image_and_create_product` | private | write | inferred | Create a Brevo Ads product from an uploaded image |
| `inferred.ads.convert_trial_to_paid` | private | billing | inferred | Convert the Brevo Ads free trial to a paid plan |
| `inferred.ads.fetch_remote_file` | private | read | inferred | Fetch a remote file through Brevo Ads |
| `inferred.ads.get_upload_url` | private | write | inferred | Get a signed upload URL for a Brevo Ads media file |
| `inferred.ads.import_store_product` | private | write | inferred | Import a product into Brevo Ads from a store URL |
| `inferred.ads.list_upgrade_plans` | private | read | inferred | List Brevo Ads upgrade plans |
| `inferred.analytics.get_analytics_studio_embed_url` | private | read | inferred | Get the Analytics studio embed URL |
| `inferred.challenges.archive_challenge` | private | write | inferred | Archive a challenge |
| `inferred.challenges.create_challenge` | private | write | inferred | Create a challenge |
| `inferred.challenges.create_challenge_step` | private | write | inferred | Add a step to a challenge |
| `inferred.challenges.delete_challenge` | private | destructive | inferred | Delete a challenge |
| `inferred.challenges.delete_challenge_step` | private | destructive | inferred | Delete a step of a challenge |
| `inferred.challenges.export_participations` | private | read | inferred | Export the participations of a challenge |
| `inferred.challenges.get_challenge` | private | read | inferred | Get a challenge |
| `inferred.challenges.get_participation_step_media` | private | read | inferred | Get the media a participant submitted for a step |
| `inferred.challenges.get_reward` | private | read | inferred | Get a reward available for challenges |
| `inferred.challenges.get_statistics_summary` | private | read | inferred | Get challenge statistics summary |
| `inferred.challenges.list_challenge_steps` | private | read | inferred | List the steps of a challenge |
| `inferred.challenges.list_challenges` | private | read | inferred | List challenges |
| `inferred.challenges.list_rewards` | private | read | inferred | List rewards available for challenges |
| `inferred.challenges.publish_challenge` | private | write | inferred | Publish a challenge |
| `inferred.challenges.replace_challenge_steps` | private | write | inferred | Replace all steps of a challenge |
| `inferred.challenges.set_challenge_branding` | private | write | inferred | Set the branding of a challenge |
| `inferred.challenges.update_challenge` | private | write | inferred | Update a challenge |
| `inferred.challenges.update_challenge_step` | private | write | inferred | Update a step of a challenge |
| `inferred.challenges.upload_challenge_terms_file` | private | write | inferred | Upload the terms file of a challenge |
| `inferred.conversions.create_goal` | private | write | inferred | Create a conversion goal |
| `inferred.conversions.delete_goal` | private | destructive | inferred | Delete a conversion goal |
| `inferred.conversions.export_goal_report` | private | write | inferred | Export a conversion goal report to CSV |
| `inferred.conversions.get_event_visibility_configuration` | private | read | inferred | Get the event configuration for conversions |
| `inferred.conversions.get_goal` | private | read | inferred | Get a conversion goal |
| `inferred.conversions.get_goal_bar_chart` | private | read | inferred | Get the conversions chart of a goal |
| `inferred.conversions.get_goal_channel_data` | private | read | inferred | Get the channel breakdown of a goal |
| `inferred.conversions.get_goal_marketing_activity` | private | read | inferred | Get the campaigns that drove a goal |
| `inferred.conversions.get_goal_products` | private | read | inferred | Get the products sold for a goal |
| `inferred.conversions.get_settings` | private | read | inferred | Get conversion settings |
| `inferred.conversions.list_goals` | private | read | inferred | List conversion goals |
| `inferred.conversions.set_goal_status` | private | write | inferred | Pause, resume or pin a conversion goal |
| `inferred.conversions.update_goal` | private | write | inferred | Edit a conversion goal |
| `inferred.conversions.update_settings` | private | write | inferred | Update conversion settings |
| `inferred.ecommerce.advance_onboarding` | private | write | inferred | Move the ecommerce onboarding to a step |
| `inferred.ecommerce.complete_onboarding` | private | write | inferred | Complete the ecommerce onboarding |
| `inferred.ecommerce.count_orders` | private | read | inferred | Count ecommerce orders |
| `inferred.ecommerce.create_coupon_collection` | private | write | inferred | Create a coupon collection |
| `inferred.ecommerce.export_dashboard` | private | write | inferred | Export the ecommerce dashboard |
| `inferred.ecommerce.export_products_performance` | private | write | inferred | Export product performance |
| `inferred.ecommerce.export_retention_breakdown` | private | write | inferred | Export the retention breakdown |
| `inferred.ecommerce.export_retention_cohorts` | private | write | inferred | Export retention cohorts |
| `inferred.ecommerce.export_revenue_breakdown` | private | write | inferred | Export the revenue breakdown |
| `inferred.ecommerce.get_back_in_stock_summary` | private | read | inferred | Get the back-in-stock summary |
| `inferred.ecommerce.get_bfcm_checklist` | private | read | inferred | Get the Black Friday checklist |
| `inferred.ecommerce.get_catalog_products_metainfo` | private | read | inferred | Get the meta-information keys of catalog products |
| `inferred.ecommerce.get_contact_performance` | private | read | inferred | Get the purchase summary of a customer |
| `inferred.ecommerce.get_coupon_collection` | private | read | inferred | Get a coupon collection |
| `inferred.ecommerce.get_dashboard_live_feed` | private | read | inferred | Get the ecommerce live feed |
| `inferred.ecommerce.get_dashboard_performance` | private | read | inferred | Get ecommerce dashboard performance |
| `inferred.ecommerce.get_retention_breakdown` | private | read | inferred | Get the customer retention breakdown |
| `inferred.ecommerce.get_revenue_primary_breakdown` | private | read | inferred | Get the revenue breakdown |
| `inferred.ecommerce.get_revenue_secondary_breakdown` | private | read | inferred | Get the second-level revenue breakdown |
| `inferred.ecommerce.list_back_in_stock_products` | private | read | inferred | List products with back-in-stock requests |
| `inferred.ecommerce.list_categories` | private | read | inferred | List product categories |
| `inferred.ecommerce.list_contact_products` | private | read | inferred | List products linked to a contact |
| `inferred.ecommerce.list_coupon_collections` | private | read | inferred | List coupon collections |
| `inferred.ecommerce.list_orders` | private | read | inferred | List ecommerce orders |
| `inferred.ecommerce.list_product_bundles` | private | read | inferred | List products bought together with a product |
| `inferred.ecommerce.list_product_variants_performance` | private | read | inferred | List variant performance of a product |
| `inferred.ecommerce.list_products_debug` | private | read | inferred | List raw synced products |
| `inferred.ecommerce.list_products_performance` | private | read | inferred | List product performance |
| `inferred.ecommerce.list_retention_cohorts` | private | read | inferred | List retention cohorts |
| `inferred.ecommerce.list_top_products` | private | read | inferred | List top products |
| `inferred.ecommerce.search_catalog_categories` | private | read | inferred | Search ecommerce catalog categories |
| `inferred.ecommerce.search_catalog_products` | private | read | inferred | Search ecommerce catalog products |
| `inferred.ecommerce.search_contacts` | private | read | inferred | Search ecommerce customers |
| `inferred.ecommerce.search_products` | private | read | inferred | Search ecommerce products |
| `inferred.ecommerce.start_onboarding` | private | write | inferred | Start the ecommerce onboarding |
| `inferred.ecommerce.upload_coupons_csv` | private | write | inferred | Upload a coupons CSV to a collection |
| `inferred.event_logs.export_event_logs` | private | write | inferred | Export event logs |
| `inferred.insights.ask_agent` | private | write | inferred | Ask the Brevo insights AI agent a question |
| `inferred.insights.get_agent_chat_thread` | private | read | inferred | Open a past conversation with the Brevo insights AI agent |
| `inferred.insights.list_agent_suggestions` | private | read | inferred | Get suggested questions for the insights AI agent |
| `inferred.insights.send_agent_answer_feedback` | private | write | inferred | Rate an answer of the Brevo insights AI agent |
| `inferred.loyalty.activate_app` | private | write | inferred | Activate the Loyalty app |
| `inferred.loyalty.create_balance_definition` | private | write | inferred | Create a loyalty balance definition |
| `inferred.loyalty.create_program` | private | write | inferred | Create a loyalty program |
| `inferred.loyalty.create_reminders` | private | write | inferred | Create loyalty reminder events |
| `inferred.loyalty.create_reward` | private | write | inferred | Create a loyalty reward |
| `inferred.loyalty.create_rule` | private | write | inferred | Create a loyalty rule |
| `inferred.loyalty.create_tier` | private | write | inferred | Create a loyalty tier |
| `inferred.loyalty.create_tier_group` | private | write | inferred | Create a loyalty tier group |
| `inferred.loyalty.delete_balance_definition` | private | destructive | inferred | Delete a loyalty balance definition |
| `inferred.loyalty.delete_program` | private | destructive | inferred | Delete a loyalty program |
| `inferred.loyalty.delete_reminders` | private | destructive | inferred | Delete loyalty reminder events |
| `inferred.loyalty.delete_reward` | private | destructive | inferred | Delete a loyalty reward |
| `inferred.loyalty.delete_rule` | private | destructive | inferred | Delete a loyalty rule |
| `inferred.loyalty.delete_tier` | private | destructive | inferred | Delete a loyalty tier |
| `inferred.loyalty.delete_tier_group` | private | destructive | inferred | Delete a loyalty tier group |
| `inferred.loyalty.get_balance_definition` | private | read | inferred | Get a loyalty balance definition |
| `inferred.loyalty.get_contact_merge_rules` | private | read | inferred | Get loyalty contact-merge rules |
| `inferred.loyalty.get_event_visibility` | private | read | inferred | List events usable in loyalty rules |
| `inferred.loyalty.get_expression_reference` | private | read | inferred | Get the rule expression reference |
| `inferred.loyalty.get_feature_toggles` | private | read | inferred | Get Loyalty feature toggles |
| `inferred.loyalty.get_operator_matrix` | private | read | inferred | Get the rule operator matrix |
| `inferred.loyalty.get_program` | private | read | inferred | Get a loyalty program |
| `inferred.loyalty.get_program_diff` | private | read | inferred | Get unpublished changes of a loyalty program |
| `inferred.loyalty.get_reward` | private | read | inferred | Get a loyalty reward |
| `inferred.loyalty.get_rule` | private | read | inferred | Get a loyalty rule |
| `inferred.loyalty.get_tier_group` | private | read | inferred | Get a loyalty tier group |
| `inferred.loyalty.list_balance_definitions` | private | read | inferred | List loyalty balance definitions |
| `inferred.loyalty.list_reminders` | private | read | inferred | List loyalty reminder events |
| `inferred.loyalty.list_reward_products` | private | read | inferred | List products or categories for a reward |
| `inferred.loyalty.list_reward_tiers` | private | read | inferred | List the tiers a reward is limited to |
| `inferred.loyalty.list_rewards` | private | read | inferred | List loyalty rewards |
| `inferred.loyalty.list_rule_actions` | private | read | inferred | List actions available in loyalty rules |
| `inferred.loyalty.list_rule_operators` | private | read | inferred | List operators available in loyalty rules |
| `inferred.loyalty.list_rules` | private | read | inferred | List loyalty rules |
| `inferred.loyalty.list_tier_group_tiers` | private | read | inferred | List the tiers of a tier group |
| `inferred.loyalty.list_tier_groups` | private | read | inferred | List loyalty tier groups |
| `inferred.loyalty.list_tiers` | private | read | inferred | List loyalty tiers |
| `inferred.loyalty.publish_program` | private | write | inferred | Publish a loyalty program |
| `inferred.loyalty.rename_balance_definition` | private | write | inferred | Rename a loyalty balance definition |
| `inferred.loyalty.schedule_reward_codes_import` | private | write | inferred | Import uploaded coupon codes into a reward |
| `inferred.loyalty.search_reward_products` | private | read | inferred | Search products or categories for a reward |
| `inferred.loyalty.set_reward_tiers` | private | write | inferred | Set the tiers a reward is limited to |
| `inferred.loyalty.update_balance_definition` | private | write | inferred | Update a loyalty balance definition |
| `inferred.loyalty.update_contact_merge_rules` | private | write | inferred | Update loyalty contact-merge rules |
| `inferred.loyalty.update_program` | private | write | inferred | Update a loyalty program |
| `inferred.loyalty.update_reminders` | private | write | inferred | Update loyalty reminder events |
| `inferred.loyalty.update_reward` | private | write | inferred | Update a loyalty reward |
| `inferred.loyalty.update_rule` | private | write | inferred | Update a loyalty rule |
| `inferred.loyalty.update_tier` | private | write | inferred | Update a loyalty tier |
| `inferred.loyalty.update_tier_group` | private | write | inferred | Update a loyalty tier group |
| `inferred.loyalty.upload_reward_codes_csv` | private | write | inferred | Upload a coupon-code CSV for rewards |
| `inferred.loyalty.validate_expression` | private | read | inferred | Validate a loyalty rule expression |
| `inferred.referral.create_referral_program` | private | write | inferred | Create the referral program |
| `inferred.referral.create_reward` | private | write | inferred | Create a referral reward |
| `inferred.referral.delete_reward` | private | destructive | inferred | Delete a referral reward |
| `inferred.referral.get_event_visibility` | private | read | inferred | List events usable in the referral program |
| `inferred.referral.get_referral_program` | private | read | inferred | Get the referral program |
| `inferred.referral.list_contact_attributes` | private | read | inferred | List contact attributes for the referral program |
| `inferred.referral.list_products` | private | read | inferred | List products for referral rewards |
| `inferred.referral.publish_referral_program` | private | write | inferred | Publish the referral program |
| `inferred.referral.search_products` | private | read | inferred | Search products for referral rewards |
| `inferred.referral.update_referral_program` | private | write | inferred | Update the referral program |
| `inferred.referral.update_reward` | private | write | inferred | Update a referral reward |
| `inferred.rewards.create_catalog` | private | write | inferred | Create a reward catalog |
| `inferred.rewards.create_reward` | private | write | inferred | Create a reward in the library |
| `inferred.rewards.create_reward_cap` | private | write | inferred | Create a cap on a reward |
| `inferred.rewards.delete_reward` | private | destructive | inferred | Delete a reward of the library |
| `inferred.rewards.delete_reward_cap` | private | destructive | inferred | Delete a cap of a reward |
| `inferred.rewards.get_dashboard_activity` | private | read | inferred | List recent reward activity |
| `inferred.rewards.get_dashboard_summary` | private | read | inferred | Get the rewards dashboard summary |
| `inferred.rewards.get_reward` | private | read | inferred | Get a reward of the library |
| `inferred.rewards.list_catalog_entities` | private | read | inferred | List products or categories for rewards |
| `inferred.rewards.list_catalogs` | private | read | inferred | List reward catalogs |
| `inferred.rewards.list_reward_caps` | private | read | inferred | List the caps of a reward |
| `inferred.rewards.list_rewards` | private | read | inferred | List rewards of the library |
| `inferred.rewards.publish_reward` | private | write | inferred | Publish a reward of the library |
| `inferred.rewards.schedule_code_pool_import` | private | write | inferred | Import uploaded codes into a reward |
| `inferred.rewards.search_catalog_entities` | private | read | inferred | Search products or categories for rewards |
| `inferred.rewards.update_reward` | private | write | inferred | Update a reward of the library |
| `inferred.rewards.update_reward_cap` | private | write | inferred | Update a cap of a reward |
| `inferred.rewards.upload_code_pool` | private | write | inferred | Upload a code file for a reward |
| `inferred.social.connect_x_account` | private | integration | inferred | Connect an X (Twitter) account to the Social tool |
| `inferred.social.disconnect_account` | private | integration | inferred | Disconnect a social account |
| `inferred.social.generate_captions` | private | write | inferred | Generate social post captions with AI |
| `inferred.social.get_account_info` | private | read | inferred | Get the Social tool account and connected channels |
| `inferred.social.get_lead_and_sentiment_metrics` | private | read | inferred | Get social lead and sentiment metrics |
| `inferred.social.list_posts` | private | read | inferred | List social posts with their sentiment |
| `inferred.social.publish_post` | private | sends_messages | inferred | Publish a post to social networks |
| `inferred.social.sync_post` | private | write | inferred | Refresh the stats of a social post |
| `inferred.wallet.count_installations` | private | read | inferred | Count wallet pass installations by vendor |
| `inferred.wallet.create_certificate` | private | integration | inferred | Add an Apple Wallet certificate |
| `inferred.wallet.create_location` | private | write | inferred | Create a wallet location |
| `inferred.wallet.create_manifest` | private | integration | inferred | Add a Google Wallet issuer manifest |
| `inferred.wallet.create_pass` | private | write | inferred | Create a wallet pass |
| `inferred.wallet.delete_certificate` | private | destructive | inferred | Delete an Apple Wallet certificate |
| `inferred.wallet.delete_location` | private | destructive | inferred | Delete a wallet location |
| `inferred.wallet.delete_manifest` | private | destructive | inferred | Delete a wallet issuer manifest |
| `inferred.wallet.delete_pass` | private | destructive | inferred | Delete a wallet pass |
| `inferred.wallet.duplicate_pass` | private | write | inferred | Duplicate a wallet pass |
| `inferred.wallet.export_pass_installations` | private | read | inferred | Export the installations of a wallet pass |
| `inferred.wallet.get_account_localization` | private | read | inferred | Get wallet localization settings |
| `inferred.wallet.get_credentials` | private | read | inferred | Get wallet credentials |
| `inferred.wallet.get_location` | private | read | inferred | Get a wallet location |
| `inferred.wallet.get_pass_editor` | private | read | inferred | Get a wallet pass for editing |
| `inferred.wallet.get_pass_install_token` | private | read | inferred | Get a pass installation token for a contact |
| `inferred.wallet.list_locations` | private | read | inferred | List wallet locations |
| `inferred.wallet.list_passes` | private | read | replayed | List wallet passes |
| `inferred.wallet.move_pass_contacts` | private | write | inferred | Move contacts from one wallet pass to another |
| `inferred.wallet.rename_certificate` | private | integration | inferred | Rename an Apple Wallet certificate |
| `inferred.wallet.rename_manifest` | private | integration | inferred | Rename a wallet issuer manifest |
| `inferred.wallet.reset_pass_locale` | private | destructive | inferred | Remove a language from a wallet pass |
| `inferred.wallet.save_pass_design` | private | write | inferred | Save the design of a wallet pass |
| `inferred.wallet.search_contacts` | private | read | inferred | Search contacts for a wallet pass |
| `inferred.wallet.translate_pass_locale` | private | write | inferred | Auto-translate a wallet pass into a language |
| `inferred.wallet.update_certificate` | private | integration | inferred | Replace an Apple Wallet certificate |
| `inferred.wallet.update_location` | private | write | inferred | Update a wallet location |
| `inferred.wallet.update_manifest` | private | integration | inferred | Replace a wallet issuer manifest |
| `inferred.wallet.update_pass` | private | write | inferred | Update a wallet pass |
| `inferred.wallet.update_pass_localization` | private | write | inferred | Set the languages of a wallet pass |
| `api.activate_the_e_commerce_app` | public | write | documented | Activate the eCommerce app |
| `api.add_subscription_to_tier` | public | write | documented | Assign a tier |
| `api.begin_transaction` | public | write | documented | Create new transaction |
| `api.cancel_transaction` | public | write | documented | Cancel transaction |
| `api.complete_redeem_transaction` | public | write | documented | Complete redeem voucher request |
| `api.complete_transaction` | public | write | documented | Complete transaction |
| `api.create_balance_definition` | public | write | documented | Create balance definition |
| `api.create_balance_limit` | public | write | documented | Create balance limits |
| `api.create_balance_order` | public | write | documented | Create balance order |
| `api.create_batch_order` | public | write | documented | Create orders in batch |
| `api.create_coupon_collection` | public | write | documented | Create а coupon collection |
| `api.create_coupons` | public | write | documented | Create coupons for a coupon collection |
| `api.create_new_l_p` | public | write | documented | Create loyalty program |
| `api.create_order` | public | write | documented | Managing the status of the order |
| `api.create_payment_request` | public | sends_messages | documented | Create a payment request |
| `api.create_product_alert` | public | write | documented | Create a product alert for a contact |
| `api.create_reward` | public | write | documented | Create a reward |
| `api.create_subscription_balances` | public | write | documented | Create subscription balances |
| `api.create_tier_for_tier_group` | public | write | documented | Create a tier |
| `api.create_tier_group` | public | write | documented | Create a tier group |
| `api.create_update_batch_category` | public | write | documented | Create categories in batch |
| `api.create_update_batch_products` | public | write | documented | Create products in batch |
| `api.create_update_category` | public | write | documented | Create/Update a category |
| `api.create_update_product` | public | write | documented | Create/Update a product |
| `api.create_voucher` | public | write | documented | Create a voucher |
| `api.delete_balance_definition` | public | destructive | documented | Delete balance definition |
| `api.delete_balance_limit` | public | destructive | documented | Delete balance limit |
| `api.delete_contact_members` | public | destructive | documented | Delete subscription member |
| `api.delete_contact_subscription` | public | destructive | documented | Delete subscription |
| `api.delete_loyalty_program` | public | destructive | documented | Delete Loyalty Program |
| `api.delete_payment_request` | public | destructive | documented | Delete a payment request. |
| `api.delete_tier` | public | destructive | documented | Delete tier |
| `api.delete_tier_group` | public | destructive | documented | Delete tier group |
| `api.get_active_balances_api` | public | read | documented | Get Active Balances API |
| `api.get_attributed_product_sales_for_a_single_brevo_campaign_or_workflow` | public | read | documented | Get attributed product sales for a single Brevo campaign or workflow |
| `api.get_attribution_metrics_for_one_or_more_brevo_campaigns_or_workflows` | public | read | documented | Get attribution metrics for one or more Brevo campaigns or workflows |
| `api.get_balance_definition` | public | read | documented | Get balance definition |
| `api.get_balance_definition_list` | public | read | documented | Get balance definition list |
| `api.get_balance_limit` | public | read | documented | Get balance limits |
| `api.get_categories` | public | read | documented | Return all your categories |
| `api.get_category_info` | public | read | documented | Get a category details |
| `api.get_code_count` | public | read | documented | Get code count |
| `api.get_contact_balances` | public | read | documented | Get balance list |
| `api.get_coupon_collection` | public | read | documented | Get a coupon collection by id |
| `api.get_coupon_collections` | public | read | documented | Get all your coupon collections |
| `api.get_detailed_attribution_metrics_for_a_single_brevo_campaign_or_workflow` | public | read | documented | Get detailed attribution metrics for a single Brevo campaign or workflow |
| `api.get_l_p_list` | public | read | verified | Get loyalty program list |
| `api.get_list_of_tier_groups` | public | read | documented | List tier groups |
| `api.get_loyalty_program_info` | public | read | documented | Get loyalty program Info |
| `api.get_loyalty_program_tier` | public | read | documented | List tiers |
| `api.get_orders` | public | read | documented | Get order details |
| `api.get_parameter_subscription_info` | public | read | documented | Get Subscription Data |
| `api.get_payment_request` | public | read | documented | Get payment request details |
| `api.get_product_info` | public | read | documented | Get a product's details |
| `api.get_products` | public | read | documented | Return all your products |
| `api.get_reward_information` | public | read | documented | Get reward information |
| `api.get_reward_page_api` | public | read | documented | Get Reward Page API |
| `api.get_subscription_balances` | public | read | documented | Get subscription balances |
| `api.get_the_iso4217_compliant_display_currency_code_for_your_brevo_account` | public | read | documented | Get the ISO 4217 compliant display currency code for your Brevo account |
| `api.get_tier_group` | public | read | documented | Get tier group |
| `api.get_transaction_history_api` | public | read | documented | Get Transaction History API |
| `api.get_voucher_for_a_contact` | public | read | documented | Get voucher for a contact |
| `api.get_wallet_pass_install_url` | public | read | documented | Get a pass installation URL for a contact |
| `api.partially_update_loyalty_program` | public | write | documented | Partially update loyalty program |
| `api.publish_loyalty_program` | public | write | documented | Publish loyalty program |
| `api.redeem_voucher` | public | write | documented | Create redeem voucher request |
| `api.redeem_wallet_pass` | public | write | documented | Redeem a wallet pass |
| `api.revoke_vouchers` | public | destructive | documented | Revoke vouchers |
| `api.set_config_display_currency` | public | write | documented | Set the ISO 4217 compliant display currency code for your Brevo account |
| `api.subscribe_member_to_a_subscription` | public | write | documented | Create subscription member |
| `api.subscribe_to_loyalty_program` | public | write | documented | Create subscription |
| `api.update_balance_definition` | public | write | documented | Update balance definition |
| `api.update_balance_limit` | public | write | documented | Updates balance limit |
| `api.update_coupon_collection` | public | write | documented | Update a coupon collection by id |
| `api.update_loyalty_program` | public | write | documented | Update loyalty program |
| `api.update_tier` | public | write | documented | Update tier |
| `api.update_tier_group` | public | write | documented | Update tier group |
| `api.validate_reward` | public | write | documented | Validate a reward |
| `mcp.agent_insight_invoke_agent` | mcp | read | verified | Answer an analytics question about email, SMS or WhatsApp performance |

## Email campaigns (192)

| id | surface | kind | status | name |
|---|---|---|---|---|
| `email_campaigns.add_test_emails` | private | write | verified | Add test list addresses |
| `email_campaigns.add_to_folder` | private | write | inferred | Add campaigns to a folder |
| `email_campaigns.archive_campaigns` | private | write | verified | Archive email campaigns |
| `email_campaigns.assign_tags` | private | write | inferred | Assign tags to campaigns |
| `email_campaigns.cancel_campaign` | private | write | inferred | Cancel a campaign being sent |
| `email_campaigns.count_recipients` | private | read | verified | Count recipients for a recipient selection |
| `email_campaigns.create_ab_campaign` | private | write | inferred | Create an A/B test email campaign |
| `email_campaigns.create_campaign` | private | write | verified | Create an email campaign draft |
| `email_campaigns.delete_campaigns` | private | destructive | verified | Delete email campaigns |
| `email_campaigns.download_campaign_pdf` | private | read | verified | Download a campaign email as PDF |
| `email_campaigns.download_report_pdf` | private | read | verified | Download a campaign report as PDF |
| `email_campaigns.duplicate_campaign` | private | write | verified | Duplicate an email campaign |
| `email_campaigns.export_marketing_statistics_csv` | private | read | verified | Export email campaign statistics (CSV) |
| `email_campaigns.export_report_csv` | private | read | verified | Export a campaign report as CSV (emailed) |
| `email_campaigns.generate_inbox_previews` | private | write | verified | Generate inbox previews across email clients |
| `email_campaigns.get_ab_test_report` | private | read | inferred | Get A/B test results of a campaign |
| `email_campaigns.get_campaign` | private | read | verified | Get an email campaign |
| `email_campaigns.get_campaign_calendar` | private | read | verified | Get campaign send-date calendar |
| `email_campaigns.get_campaign_count` | private | read | verified | Count email campaigns |
| `email_campaigns.get_campaign_links` | private | read | inferred | List the links of a sent campaign (edit links) |
| `email_campaigns.get_campaign_timeline` | private | read | verified | Get a campaign's activity timeline |
| `email_campaigns.get_campaigns_click_stats` | private | read | verified | Get click statistics for campaigns in the listing |
| `email_campaigns.get_campaigns_config` | private | read | verified | Get email campaign settings and plan limits |
| `email_campaigns.get_campaigns_folders` | private | read | inferred | Get folders of campaigns |
| `email_campaigns.get_campaigns_tags` | private | read | inferred | Get tags of campaigns |
| `email_campaigns.get_content` | private | read | verified | Get campaign email content (HTML and text) |
| `email_campaigns.get_default_settings` | private | read | verified | Get default campaign settings |
| `email_campaigns.get_editor_account` | private | read | verified | Get email editor account context |
| `email_campaigns.get_inbox_preview_status` | private | read | verified | Check if inbox previews are available |
| `email_campaigns.get_inbox_previews` | private | read | verified | Get inbox preview results |
| `email_campaigns.get_language_settings` | private | read | verified | Get multi-language feature settings |
| `email_campaigns.get_marketing_statistics` | private | read | verified | Get marketing campaign statistics |
| `email_campaigns.get_report_bounces` | private | read | verified | Get campaign bounce breakdown (deliverability) |
| `email_campaigns.get_report_by_browser` | private | read | inferred | Get opens and clicks by browser / email client |
| `email_campaigns.get_report_by_country` | private | read | inferred | Get campaign statistics by country |
| `email_campaigns.get_report_by_device` | private | read | inferred | Get opens and clicks by device |
| `email_campaigns.get_report_by_domain` | private | read | inferred | Get campaign deliverability by recipient domain |
| `email_campaigns.get_report_by_list` | private | read | verified | Get campaign statistics per recipient list |
| `email_campaigns.get_report_click_heatmap` | private | read | inferred | Get the clicks heatmap |
| `email_campaigns.get_report_conversions` | private | read | inferred | Get campaign conversions |
| `email_campaigns.get_report_details` | private | read | verified | Get campaign report header details |
| `email_campaigns.get_report_map` | private | read | inferred | Get opens or clicks distribution map |
| `email_campaigns.get_report_opens_by_hour` | private | read | inferred | Get opens and clicks hour by hour |
| `email_campaigns.get_report_plan` | private | read | verified | Get campaign-report plan limits |
| `email_campaigns.get_report_stats` | private | read | verified | Get campaign statistics (report overview) |
| `email_campaigns.get_sending_health` | private | read | verified | Get email sending health verdict |
| `email_campaigns.get_social_share` | private | read | verified | Get a campaign's social share preview |
| `email_campaigns.get_template_share_link` | private | read | verified | Get a share link for a campaign's design |
| `email_campaigns.get_test_list` | private | read | verified | Get test list (settings) |
| `email_campaigns.get_upgrade_flags` | private | read | verified | Get folder/tag upgrade flags |
| `email_campaigns.get_utm_settings` | private | read | verified | Get account UTM tracking defaults |
| `email_campaigns.list_campaign_designs` | private | read | verified | List past campaigns to reuse their design |
| `email_campaigns.list_campaigns` | private | read | verified | List and search email campaigns |
| `email_campaigns.list_folders` | private | read | verified | List campaign folders |
| `email_campaigns.list_gallery_templates` | private | read | verified | List ready-to-use template gallery |
| `email_campaigns.list_languages` | private | read | verified | List languages for multi-language campaigns |
| `email_campaigns.list_layout_templates` | private | read | verified | List basic layout templates |
| `email_campaigns.list_profile_update_forms` | private | read | verified | List profile update forms |
| `email_campaigns.list_recent_recipients` | private | read | verified | List recently used campaign recipients |
| `email_campaigns.list_recipient_lists` | private | read | verified | List contact lists available as campaign recipients |
| `email_campaigns.list_recipient_segments` | private | read | verified | List segments available as campaign recipients |
| `email_campaigns.list_saved_templates` | private | read | verified | List saved email templates for a campaign design |
| `email_campaigns.list_senders` | private | read | verified | List active senders |
| `email_campaigns.list_tags` | private | read | verified | List campaign tags |
| `email_campaigns.list_tags_paged` | private | read | verified | List tags (paged) |
| `email_campaigns.list_template_tags` | private | read | verified | List template gallery categories |
| `email_campaigns.list_test_emails` | private | read | verified | List test recipients |
| `email_campaigns.list_unsubscribe_pages` | private | read | verified | List unsubscribe pages |
| `email_campaigns.mark_as_sent` | private | write | verified | Mark a suspended campaign as sent |
| `email_campaigns.preview_campaign` | private | read | verified | Preview a campaign email |
| `email_campaigns.remove_from_folder` | private | write | inferred | Remove campaigns from folder |
| `email_campaigns.remove_test_emails` | private | destructive | verified | Remove test list addresses |
| `email_campaigns.rename_campaign` | private | write | verified | Rename an email campaign |
| `email_campaigns.resend_to_non_openers` | private | sends_messages | verified | Resend a campaign to non-openers |
| `email_campaigns.reset_design` | private | destructive | verified | Reset a campaign's design |
| `email_campaigns.resume_campaign` | private | sends_messages | inferred | Resume a suspended campaign |
| `email_campaigns.schedule_campaign` | private | sends_messages | verified | Schedule an email campaign |
| `email_campaigns.search_preview_contacts` | private | read | verified | Search contacts to preview a campaign as |
| `email_campaigns.send_test_email` | private | sends_messages | captured | Send a test email of a campaign |
| `email_campaigns.send_to_new_contacts` | private | sends_messages | inferred | Send a sent campaign to contacts added since |
| `email_campaigns.set_languages` | private | write | inferred | Set the languages of a multi-language campaign |
| `email_campaigns.share_report` | private | sends_messages | inferred | Share a campaign report by email |
| `email_campaigns.suspend_campaign` | private | write | verified | Suspend (unschedule) a scheduled campaign |
| `email_campaigns.unarchive_campaigns` | private | write | verified | Unarchive email campaigns |
| `email_campaigns.update_ab_split_rules` | private | write | inferred | Set A/B test split and winner rules |
| `email_campaigns.update_ab_subjects` | private | write | inferred | Set A/B test subject lines |
| `email_campaigns.update_campaign_link` | private | write | inferred | Edit a link in a sent campaign |
| `email_campaigns.update_content_html` | private | write | verified | Set campaign content from HTML |
| `email_campaigns.update_default_settings` | private | write | inferred | Update default campaign settings |
| `email_campaigns.update_plain_text` | private | write | verified | Edit the campaign's plain-text version |
| `email_campaigns.update_recipients` | private | write | verified | Set campaign recipients |
| `email_campaigns.update_sender` | private | write | verified | Set campaign sender |
| `email_campaigns.update_settings` | private | write | verified | Edit campaign additional settings |
| `email_campaigns.update_social_share` | private | write | verified | Create or update a campaign's social share preview |
| `email_campaigns.update_subject` | private | write | verified | Set campaign subject and preview text |
| `email_campaigns.use_template` | private | write | verified | Use a saved template as campaign content |
| `email_campaigns.validate_campaign` | private | read | verified | Check a campaign is ready to send |
| `email_campaigns.validate_content` | private | read | verified | Validate campaign content |
| `email_campaigns.validate_sender` | private | read | verified | Check a sender's deliverability status |
| `inferred.account.get_campaign_metrics_for_home` | private | read | inferred | Get metrics for recent campaigns on the home page |
| `inferred.account.get_compliance_campaign` | private | read | inferred | Get the compliance review of a campaign |
| `inferred.email_campaigns.add_test_email` | private | write | inferred | Add a test email recipient |
| `inferred.email_campaigns.apply_ai_design_modifications` | private | write | inferred | Modify an email design with AI |
| `inferred.email_campaigns.cancel_campaign` | private | write | inferred | Cancel a scheduled email campaign |
| `inferred.email_campaigns.check_sender_dmarc` | private | read | inferred | Check a sender's DMARC compatibility |
| `inferred.email_campaigns.count_items_with_deprecated_categories` | private | read | inferred | Count campaigns or templates still using deprecated categories |
| `inferred.email_campaigns.create_ab_campaign_legacy` | private | write | inferred | Create an A/B test email campaign draft (campaign API) |
| `inferred.email_campaigns.create_cadence_rule` | private | write | inferred | Create an email cadence rule |
| `inferred.email_campaigns.create_regular_campaign_legacy` | private | write | inferred | Create a regular email campaign draft (campaign API) |
| `inferred.email_campaigns.delete_cadence_rule` | private | destructive | inferred | Delete an email cadence rule |
| `inferred.email_campaigns.delete_campaign_attachment` | private | destructive | inferred | Remove the attachment of an email campaign |
| `inferred.email_campaigns.delete_campaigns_legacy` | private | destructive | inferred | Delete email campaigns (campaign API) |
| `inferred.email_campaigns.delete_test_email` | private | destructive | inferred | Remove a test email recipient |
| `inferred.email_campaigns.delete_utm_parameter` | private | destructive | inferred | Delete a custom UTM parameter |
| `inferred.email_campaigns.download_campaign_pdf_legacy` | private | read | inferred | Download a campaign as PDF (legacy) |
| `inferred.email_campaigns.export_carbon_footprint_csv` | private | read | inferred | Export the email carbon footprint report as CSV |
| `inferred.email_campaigns.generate_ai_design_images` | private | write | inferred | Generate the images of an AI-generated email design |
| `inferred.email_campaigns.generate_email_content_with_ai` | private | write | inferred | Generate an email design with AI |
| `inferred.email_campaigns.get_ab_campaign_details` | private | read | inferred | Get A/B test campaign details |
| `inferred.email_campaigns.get_ab_content_html` | private | read | inferred | Get the HTML of an A/B content version |
| `inferred.email_campaigns.get_ai_email_generation_status` | private | read | inferred | Get the status of an AI email generation |
| `inferred.email_campaigns.get_campaign_data_for_contact` | private | read | inferred | Get a campaign as it was sent to a contact |
| `inferred.email_campaigns.get_campaign_details` | private | read | inferred | Get email campaign details |
| `inferred.email_campaigns.get_campaign_html` | private | read | inferred | Get the HTML content of an email campaign |
| `inferred.email_campaigns.get_campaigns_stats_legacy` | private | read | inferred | Get statistics for several email campaigns (campaign API) |
| `inferred.email_campaigns.get_campaigns_stats_summary` | private | read | inferred | Get email campaign counters (campaign API) |
| `inferred.email_campaigns.get_carbon_footprint_report` | private | read | inferred | Get the email carbon footprint report |
| `inferred.email_campaigns.get_classic_editor_ab_content` | private | read | inferred | Get the classic editor content of an A/B version |
| `inferred.email_campaigns.get_design_editor_details` | private | read | inferred | Get the editor details of a campaign design |
| `inferred.email_campaigns.get_report_conversions` | private | read | inferred | Get the conversions attributed to an email campaign |
| `inferred.email_campaigns.get_report_list_details` | private | read | inferred | Get details of lists shown in a campaign report |
| `inferred.email_campaigns.get_report_orders_count` | private | read | inferred | Get the number of orders attributed to an email campaign |
| `inferred.email_campaigns.get_report_product_details` | private | read | inferred | Get the products sold through an email campaign |
| `inferred.email_campaigns.get_report_revenue_details` | private | read | inferred | Get the revenue attributed to an email campaign |
| `inferred.email_campaigns.get_report_segment_details` | private | read | inferred | Get details of segments shown in a campaign report |
| `inferred.email_campaigns.get_total_conversion_count` | private | read | inferred | Get the number of conversion goals defined |
| `inferred.email_campaigns.list_cadence_rules` | private | read | inferred | List email cadence rules |
| `inferred.email_campaigns.list_campaigns_for_conditions` | private | read | inferred | List campaigns for a segment or automation condition |
| `inferred.email_campaigns.list_clicked_links_by_campaigns` | private | read | inferred | List the links of campaigns for a "clicked link" condition |
| `inferred.email_campaigns.list_recent_campaigns` | private | read | inferred | List recent email campaigns to reuse their design |
| `inferred.email_campaigns.list_test_emails` | private | read | inferred | List the saved test email recipients |
| `inferred.email_campaigns.log_ai_campaign_created` | private | write | inferred | Log an AI-generated campaign creation |
| `inferred.email_campaigns.preview_ab_version_for_contact` | private | read | inferred | Preview an A/B version of an email campaign as a contact |
| `inferred.email_campaigns.preview_campaign_for_contact` | private | read | inferred | Preview an email campaign as a contact |
| `inferred.email_campaigns.recalculate_global_stats` | private | write | inferred | Recalculate the global calculated values |
| `inferred.email_campaigns.refresh_carbon_footprint_report` | private | write | inferred | Recompute the email carbon footprint report |
| `inferred.email_campaigns.rename_campaign_legacy` | private | write | inferred | Rename an email campaign (campaign API) |
| `inferred.email_campaigns.rename_design_in_classic_editor` | private | write | inferred | Rename a campaign or template from the classic editor |
| `inferred.email_campaigns.reorder_cadence_rules` | private | write | inferred | Reorder email cadence rules |
| `inferred.email_campaigns.replicate_campaign` | private | write | inferred | Duplicate an email campaign |
| `inferred.email_campaigns.requeue_campaign` | private | sends_messages | inferred | Re-queue an email campaign |
| `inferred.email_campaigns.reset_ab_content_design` | private | destructive | inferred | Reset the design of an A/B content version |
| `inferred.email_campaigns.reset_design_legacy` | private | destructive | inferred | Reset the design of an email campaign (campaign API) |
| `inferred.email_campaigns.save_ab_content_plain_text` | private | write | inferred | Save the plain-text version of an A/B content version |
| `inferred.email_campaigns.save_ab_split_rules_legacy` | private | write | inferred | Save the A/B split rules of an email campaign (campaign API) |
| `inferred.email_campaigns.save_advanced_settings_legacy` | private | write | inferred | Save the additional settings of an email campaign (campaign API) |
| `inferred.email_campaigns.save_classic_editor_content_legacy` | private | write | inferred | Save classic editor content (legacy endpoint) |
| `inferred.email_campaigns.save_language_settings` | private | write | inferred | Save the multi-language (localization) settings |
| `inferred.email_campaigns.save_social_media_details_legacy` | private | write | inferred | Save the social sharing details of an email campaign (campaign API) |
| `inferred.email_campaigns.schedule_campaign_best_time` | private | sends_messages | inferred | Schedule an email campaign at the best time |
| `inferred.email_campaigns.schedule_campaign_in_batches` | private | sends_messages | inferred | Schedule an email campaign in batches |
| `inferred.email_campaigns.search_campaigns_legacy` | private | read | inferred | Search email campaigns (campaign API listing) |
| `inferred.email_campaigns.search_contacts_by_email` | private | read | inferred | Search contacts by email in the campaign editor |
| `inferred.email_campaigns.send_campaign_now` | private | sends_messages | inferred | Send an email campaign now |
| `inferred.email_campaigns.send_test_campaign` | private | sends_messages | inferred | Send a test of an email campaign |
| `inferred.email_campaigns.start_ai_email_generation` | private | write | inferred | Start an asynchronous AI email generation |
| `inferred.email_campaigns.suspend_campaign_legacy` | private | write | inferred | Suspend a scheduled email campaign (campaign API) |
| `inferred.email_campaigns.translate_campaign_variant_with_ai` | private | write | inferred | Translate a campaign language variant with AI |
| `inferred.email_campaigns.unlink_deprecated_categories` | private | write | inferred | Remove deprecated categories from email campaigns |
| `inferred.email_campaigns.update_cadence_rule` | private | write | inferred | Update an email cadence rule |
| `inferred.email_campaigns.update_email_overload` | private | write | inferred | Update the email overload protection |
| `inferred.email_campaigns.update_frequency_cap` | private | write | inferred | Update the frequency cap |
| `inferred.email_campaigns.upload_campaign_attachment` | private | write | inferred | Attach a file to an email campaign |
| `inferred.email_campaigns.upload_social_share_image` | private | write | inferred | Upload the social sharing image of an email campaign |
| `inferred.marketing_ai.bulk_archive_campaigns` | private | write | inferred | Archive old email campaigns in bulk |
| `inferred.marketing_ai.generate_email_subject` | private | write | inferred | Generate an email subject line with AI |
| `inferred.marketing_dashboard.get_campaign_suspension_message` | private | read | inferred | Get the message attached to a campaign |
| `inferred.marketing_dashboard.list_dashboard_campaigns` | private | read | inferred | List dashboard campaigns by status |
| `inferred.marketing_dashboard.refresh_global_stats` | private | write | inferred | Refresh the dashboard global statistics |
| `api.create_email_campaign` | public | write | verified | Create an email campaign |
| `api.delete_email_campaign` | public | destructive | verified | Delete an email campaign |
| `api.email_export_recipients` | public | write | documented | Export the recipients of an email campaign |
| `api.get_ab_test_campaign_result` | public | read | documented | Get an A/B test email campaign results |
| `api.get_email_campaign` | public | read | verified | Get an email campaign report |
| `api.get_email_campaigns` | public | read | verified | Return all your created email campaigns |
| `api.get_shared_template_url` | public | read | verified | Get a shared template url |
| `api.send_email_campaign_now` | public | sends_messages | documented | Send an email campaign immediately, based on campaignId |
| `api.send_report` | public | sends_messages | documented | Send the report of a campaign |
| `api.send_test_email` | public | sends_messages | documented | Send an email campaign to your test list |
| `api.update_campaign_status` | public | write | verified | Update an email campaign status |
| `api.update_email_campaign` | public | write | verified | Update an email campaign |
| `api.upload_image_to_gallery` | public | write | documented | Upload an image to your account's image gallery |

## Forms and landing pages (72)

| id | surface | kind | status | name |
|---|---|---|---|---|
| `forms_pages.count_popup_audience` | private | read | inferred | Count the audience of a pop-up targeting rule |
| `forms_pages.create_list_for_form` | private | write | verified | Create a contact list from the form wizard |
| `forms_pages.create_popup_form` | private | write | inferred | Create a pop-up sign-up form |
| `forms_pages.create_profile_update_form` | private | write | verified | Create a profile update form |
| `forms_pages.create_subscription_form` | private | write | verified | Create a sign-up (subscription) form |
| `forms_pages.create_unsubscribe_form` | private | write | verified | Create an unsubscribe form |
| `forms_pages.create_unsubscription_page` | private | write | verified | Create an unsubscribe page |
| `forms_pages.delete_form` | private | destructive | verified | Delete a form |
| `forms_pages.delete_unsubscription_pages` | private | destructive | verified | Delete unsubscribe pages |
| `forms_pages.duplicate_form` | private | write | verified | Duplicate a form |
| `forms_pages.duplicate_unsubscription_page` | private | write | verified | Duplicate an unsubscribe page |
| `forms_pages.finalize_unsubscription_page` | private | write | verified | Finalize an unsubscribe page |
| `forms_pages.get_consent_groups_status` | private | read | verified | Get consent groups feature status |
| `forms_pages.get_form` | private | read | verified | Get a form with all its configuration |
| `forms_pages.get_form_qr_code` | private | read | inferred | Get a form's QR code image |
| `forms_pages.get_form_share_code` | private | read | verified | Get a form's public URL and embed code |
| `forms_pages.get_form_thumbnail` | private | read | inferred | Get a form's thumbnail status |
| `forms_pages.get_forms_account_config` | private | read | verified | Get the forms app account configuration |
| `forms_pages.get_landing_pages_account` | private | read | inferred | Get landing pages account access |
| `forms_pages.get_landing_pages_analytics` | private | read | inferred | Get landing pages analytics |
| `forms_pages.get_popup_tracker_status` | private | read | inferred | Get pop-up tracker onboarding status |
| `forms_pages.get_unsubscribe_survey_reasons` | private | read | verified | Get unsubscribe survey reasons for a language |
| `forms_pages.get_unsubscription_page` | private | read | verified | Get an unsubscribe page |
| `forms_pages.list_consent_groups` | private | read | verified | List consent groups for forms |
| `forms_pages.list_custom_fonts` | private | read | verified | List custom web fonts for form design |
| `forms_pages.list_form_attributes` | private | read | verified | List contact and company attributes usable as form fields |
| `forms_pages.list_form_contact_lists` | private | read | verified | List contact lists and folders available to forms |
| `forms_pages.list_form_email_templates` | private | read | verified | List confirmation templates and pages usable by forms |
| `forms_pages.list_forms` | private | read | verified | List forms |
| `forms_pages.list_landing_pages` | private | read | inferred | List landing pages |
| `forms_pages.list_popup_websites` | private | read | inferred | List websites registered for pop-up forms |
| `forms_pages.list_unsubscription_pages` | private | read | verified | List unsubscribe pages |
| `forms_pages.rename_form` | private | write | verified | Rename a form |
| `forms_pages.rename_unsubscription_page` | private | write | verified | Rename an unsubscribe page |
| `forms_pages.set_form_default_country` | private | write | verified | Set a form's default phone country |
| `forms_pages.set_form_lists` | private | write | verified | Choose the lists a sign-up form subscribes contacts to |
| `forms_pages.submit_form` | private | sends_messages | verified | Submit a sign-up form (subscribe a contact through a form) |
| `forms_pages.update_form_design` | private | write | verified | Save a form's fields and design |
| `forms_pages.update_form_messages` | private | write | verified | Update a form's success and error messages |
| `forms_pages.update_form_settings` | private | write | verified | Update a form's confirmation and advanced settings |
| `forms_pages.update_landing_page` | private | write | inferred | Update a landing page |
| `forms_pages.update_unsubscription_page_design` | private | write | verified | Save an unsubscribe page design |
| `forms_pages.update_unsubscription_page_settings` | private | write | verified | Set unsubscribe page confirmation and survey language |
| `inferred.forms.add_tracked_website` | private | write | inferred | Add a website for pop-ups / web push tracking |
| `inferred.forms.change_main_website` | private | write | inferred | Change the main tracked website |
| `inferred.forms.create_default_unsubscription_page` | private | write | inferred | Create the default unsubscription page |
| `inferred.forms.create_landing_page_site` | private | write | inferred | Create a landing page |
| `inferred.forms.create_popup_campaign` | private | write | inferred | Create a pop-up campaign |
| `inferred.forms.create_storefront_popup_campaign` | private | write | inferred | Create a storefront popup form |
| `inferred.forms.delete_landing_page_site` | private | destructive | inferred | Delete a landing page (new editor) |
| `inferred.forms.delete_popup_campaigns` | private | destructive | inferred | Delete pop-up campaigns |
| `inferred.forms.duplicate_popup_campaign` | private | write | inferred | Duplicate a pop-up campaign |
| `inferred.forms.enable_new_unsubscription_pages` | private | write | inferred | Enable the new unsubscription pages |
| `inferred.forms.get_landing_page_site` | private | read | inferred | Get a landing page (site) with its content |
| `inferred.forms.get_landing_page_template` | private | read | inferred | Get a landing page template |
| `inferred.forms.get_popup_campaign` | private | read | inferred | Get a pop-up campaign with its design |
| `inferred.forms.get_popup_campaign_settings` | private | read | inferred | Get pop-up campaign settings |
| `inferred.forms.get_popup_campaign_thumbnail` | private | read | inferred | Get pop-up campaign preview thumbnail |
| `inferred.forms.get_popup_form_page_design` | private | read | inferred | Get the design of one page of a pop-up form |
| `inferred.forms.get_popup_form_settings` | private | read | inferred | Get pop-up form display settings |
| `inferred.forms.get_tracker_onboarding_requirements` | private | read | inferred | Get pop-up / tracker onboarding requirements |
| `inferred.forms.list_landing_page_templates` | private | read | inferred | List landing page templates |
| `inferred.forms.list_popup_campaigns` | private | read | inferred | List pop-up campaigns |
| `inferred.forms.list_popup_gallery_templates` | private | read | inferred | List pop-up gallery templates |
| `inferred.forms.list_storefront_popup_campaigns` | private | read | inferred | List storefront popup forms |
| `inferred.forms.reset_popup_campaign_design` | private | destructive | inferred | Reset pop-up campaign design |
| `inferred.forms.save_landing_page_site` | private | write | inferred | Save a landing page |
| `inferred.forms.save_popup_campaign_design` | private | write | inferred | Save pop-up campaign design |
| `inferred.forms.save_popup_form_design` | private | write | inferred | Save pop-up form design |
| `inferred.forms.update_popup_campaign_settings` | private | write | inferred | Update pop-up campaign settings (activate, deactivate, targeting) |
| `inferred.forms.update_popup_form_settings` | private | write | inferred | Update pop-up form display settings (activate, deactivate, targeting) |
| `inferred.forms.update_unsubscription_page_messages` | private | write | inferred | Update unsubscription page messages |

## Lists, folders and segments (83)

| id | surface | kind | status | name |
|---|---|---|---|---|
| `inferred.lists_segments.count_segment_contacts` | private | read | inferred | Count the contacts of a saved segment |
| `inferred.lists_segments.create_list_from_contact_page` | private | write | inferred | Create a contact list (contact details page) |
| `inferred.lists_segments.create_predictive_lists` | private | write | inferred | Create predictive lists for an email campaign |
| `inferred.lists_segments.delete_predictive_lists` | private | destructive | inferred | Delete the predictive lists of an email campaign |
| `inferred.lists_segments.get_event_top_properties_legacy` | private | read | inferred | Suggest values for an event property (contacts-api) |
| `inferred.lists_segments.get_object_association_paths` | private | read | inferred | List object association paths for segment conditions |
| `inferred.lists_segments.get_object_properties_for_segments` | private | read | inferred | List attributes of an associated object for segment conditions |
| `inferred.lists_segments.get_predictive_lists` | private | read | inferred | Get the predictive lists of an email campaign |
| `inferred.lists_segments.get_predictive_segment_status` | private | read | inferred | Check whether predictive lists are available |
| `inferred.lists_segments.get_segment_attribute_values` | private | read | inferred | List the options of a category attribute for segment conditions |
| `inferred.lists_segments.list_contact_owners_for_segments` | private | read | inferred | List contact owners usable in segment conditions |
| `inferred.lists_segments.list_custom_events_legacy` | private | read | inferred | List custom events available for segmentation (contacts-api) |
| `inferred.lists_segments.list_lists_for_segments` | private | read | inferred | List contact lists for segment conditions (contacts-api) |
| `inferred.lists_segments.list_message_tags_for_segments` | private | read | inferred | List campaign tags usable in segment conditions |
| `inferred.lists_segments.list_saved_filters` | private | read | inferred | List saved (archived) contact filters |
| `inferred.lists_segments.list_segments_paginated_legacy` | private | read | inferred | List saved segments page by page (contacts-api) |
| `inferred.lists_segments.list_tags_for_segments` | private | read | inferred | List tags usable in segment conditions |
| `inferred.lists_segments.list_unified_events_legacy` | private | read | inferred | List event types available for segmentation (contacts-api) |
| `inferred.lists_segments.recreate_unengaged_segments` | private | write | inferred | Recreate the default unengaged-contacts segments |
| `inferred.lists_segments.select_predictive_lists` | private | write | inferred | Choose which predictive lists an email campaign targets |
| `inferred.lists_segments.split_segment_into_lists_legacy` | private | write | inferred | Split a segment into lists (contacts-api) |
| `inferred.segments.delete_saved_filter` | private | destructive | inferred | Delete a saved filter |
| `inferred.segments.generate_segment_conditions_with_ai` | private | read | inferred | Generate segment conditions from a prompt (AI) |
| `inferred.segments.get_async_count_results` | private | read | inferred | Get the results of asynchronous contact counts |
| `inferred.segments.get_saved_filter` | private | read | inferred | Get a saved filter |
| `inferred.segments.list_custom_events` | private | read | replayed | List custom events for the segment builder |
| `inferred.segments.list_multi_category_attribute_options` | private | read | inferred | List the options of a multiple-choice contact attribute |
| `inferred.segments.list_object_attributes_for_segment_builder` | private | read | inferred | List attributes of an associated object for the segment builder |
| `inferred.segments.list_saved_filter_contacts` | private | read | inferred | List the contacts of a saved filter |
| `inferred.segments.send_ai_segment_feedback` | private | write | inferred | Send feedback on an AI-generated segment |
| `lists_segments.add_contacts_to_lists` | private | write | verified | Add contacts to lists |
| `lists_segments.check_folder_dependencies` | private | read | verified | Check automations that use a list or folder |
| `lists_segments.check_list_dependencies` | private | read | verified | Check automations that use a list |
| `lists_segments.check_segment_dependencies` | private | read | verified | Check automations that use a segment |
| `lists_segments.count_list_contacts` | private | read | verified | Count the contacts of a list |
| `lists_segments.create_folder` | private | write | verified | Create a list folder |
| `lists_segments.create_list` | private | write | verified | Create a contact list |
| `lists_segments.create_segment` | private | write | verified | Create a segment |
| `lists_segments.create_segment_folder` | private | write | verified | Create a segment folder |
| `lists_segments.delete_folder` | private | destructive | verified | Delete a list folder and its lists |
| `lists_segments.delete_list` | private | destructive | verified | Delete a contact list |
| `lists_segments.delete_segment` | private | destructive | verified | Delete a segment |
| `lists_segments.delete_segment_folder` | private | destructive | verified | Delete a segment folder and its segments |
| `lists_segments.duplicate_list` | private | write | verified | Duplicate a contact list |
| `lists_segments.duplicate_segment` | private | write | verified | Duplicate a segment |
| `lists_segments.export_list_contacts` | private | write | verified | Export the contacts of a list |
| `lists_segments.get_list_details` | private | read | verified | Get list details (legacy) |
| `lists_segments.get_list_settings_page` | private | read | verified | Get list settings page (legacy, with tokens) |
| `lists_segments.get_segment_counts` | private | read | verified | Get segment contact counts |
| `lists_segments.get_segment_settings` | private | read | verified | Get segment editor settings |
| `lists_segments.get_unengaged_definition` | private | read | verified | Get the unengaged contacts definition |
| `lists_segments.list_folders` | private | read | verified | List list folders |
| `lists_segments.list_list_contacts` | private | read | verified | List the contacts of a list |
| `lists_segments.list_lists` | private | read | verified | List contact lists |
| `lists_segments.list_lists_and_segments` | private | read | verified | List all folders, lists and segments |
| `lists_segments.list_lists_by_folder` | private | read | verified | List lists grouped by folder |
| `lists_segments.list_segment_associations` | private | read | verified | List associated objects usable in segment conditions |
| `lists_segments.list_segment_campaigns` | private | read | verified | List campaigns usable in segment conditions |
| `lists_segments.list_segment_contact_owners` | private | read | verified | List contact owners for segment conditions |
| `lists_segments.list_segment_event_property_values` | private | read | verified | List top values of an event property |
| `lists_segments.list_segment_event_types` | private | read | verified | List events usable in segment conditions |
| `lists_segments.list_segment_filter_properties` | private | read | verified | List segment filter fields |
| `lists_segments.list_segment_folders` | private | read | verified | List segment folders |
| `lists_segments.list_segments` | private | read | verified | List segments |
| `lists_segments.move_contacts_to_list` | private | write | verified | Move contacts from one list to another |
| `lists_segments.move_list` | private | write | verified | Move a list to another folder |
| `lists_segments.move_segment` | private | write | verified | Move a segment to another folder |
| `lists_segments.preview_segment_count` | private | read | verified | Count contacts matching segment conditions |
| `lists_segments.recalculate_list_counts` | private | write | verified | Recalculate list contact counts |
| `lists_segments.refresh_segment_count` | private | write | verified | Refresh segment contact counts |
| `lists_segments.remove_contacts_from_all_lists` | private | write | verified | Remove contacts from all lists |
| `lists_segments.remove_contacts_from_list` | private | write | verified | Remove contacts from a list |
| `lists_segments.remove_contacts_in_other_lists_from_list` | private | destructive | verified | Remove from a list the contacts that are in other lists |
| `lists_segments.remove_list_contacts_from_other_lists` | private | destructive | verified | Remove this list's contacts from all other lists |
| `lists_segments.rename_folder` | private | write | verified | Rename a list folder |
| `lists_segments.rename_list` | private | write | verified | Rename a contact list |
| `lists_segments.rename_segment` | private | write | verified | Rename a segment |
| `lists_segments.rename_segment_folder` | private | write | verified | Rename a segment folder |
| `lists_segments.restore_unengaged_definition` | private | write | inferred | Restore the default unengaged contacts definition |
| `lists_segments.split_segment_into_lists` | private | write | inferred | Split a segment into lists |
| `lists_segments.update_list_settings` | private | write | verified | Update list campaign settings |
| `lists_segments.update_segment` | private | write | verified | Edit segment conditions |
| `lists_segments.update_unengaged_definition` | private | write | inferred | Change the unengaged contacts definition |

## Meetings (26)

| id | surface | kind | status | name |
|---|---|---|---|---|
| `meetings.book_meeting` | private | sends_messages | verified | Schedule a meeting |
| `meetings.cancel_meeting` | private | sends_messages | verified | Cancel a meeting |
| `meetings.connect_google_calendar` | private | integration | inferred | Connect a Google or Outlook calendar |
| `meetings.create_guest` | private | write | verified | Create a meeting guest |
| `meetings.create_meeting_type` | private | write | verified | Create a meeting type |
| `meetings.delete_meeting_type` | private | destructive | verified | Delete a meeting type |
| `meetings.get_cancellation_policy` | private | read | verified | Get the cancellation policy |
| `meetings.get_default_availability` | private | read | verified | Get default weekly availability |
| `meetings.get_meeting_address_prefill` | private | read | verified | Get the prefilled in-person meeting address |
| `meetings.get_meeting_questionnaire_answers` | private | read | verified | Get a meeting's questionnaire answers |
| `meetings.get_my_profile` | private | read | verified | Get my meetings profile and booking page settings |
| `meetings.get_plan` | private | read | verified | Get the Meetings plan and features |
| `meetings.get_public_availability` | private | read | verified | Get bookable slots for a meeting type |
| `meetings.get_public_booking_page` | private | read | verified | Get a public booking page |
| `meetings.get_reminder_settings` | private | read | verified | Get meeting reminder settings |
| `meetings.get_team` | private | read | verified | Get the meetings team booking page |
| `meetings.get_video_integrations` | private | read | verified | Get connected video conferencing integrations |
| `meetings.list_calendar_events` | private | read | verified | List meetings in a date range (calendar view) |
| `meetings.list_meeting_types` | private | read | verified | List meeting types |
| `meetings.list_meetings` | private | read | verified | List scheduled meetings |
| `meetings.list_timezones` | private | read | verified | List time zones |
| `meetings.update_booking_page_settings` | private | write | verified | Update the booking page |
| `meetings.update_booking_window` | private | write | verified | Set how far ahead meetings can be booked |
| `meetings.update_default_availability` | private | write | verified | Set default weekly availability |
| `meetings.update_meeting_type` | private | write | verified | Update a meeting type |
| `meetings.update_onboarding_step` | private | write | verified | Advance the Meetings onboarding step |

## Phone (7)

| id | surface | kind | status | name |
|---|---|---|---|---|
| `phone.buy_phone_number` | private | billing | inferred | Buy a phone number |
| `phone.get_account` | private | read | verified | Get the Phone organization and user account |
| `phone.get_calls_report` | private | read | inferred | Get the calls report |
| `phone.get_plan` | private | read | verified | Get the Phone plan and features |
| `phone.list_call_history` | private | read | inferred | List call history |
| `phone.list_phone_lines` | private | read | inferred | List phone lines |
| `phone.search_available_phone_numbers` | private | read | inferred | Search phone numbers to buy |

## SMS, WhatsApp and push (224)

| id | surface | kind | status | name |
|---|---|---|---|---|
| `inferred.conversions.get_push_campaign_conversions` | private | read | inferred | Get conversions of push campaigns |
| `inferred.conversions.get_sms_campaign_conversions` | private | read | inferred | Get conversions of SMS campaigns |
| `inferred.conversions.get_whatsapp_campaign_conversions` | private | read | inferred | Get conversions of WhatsApp campaigns |
| `inferred.marketing_dashboard.requeue_sms_campaign` | private | sends_messages | inferred | Re-queue a suspended SMS campaign |
| `inferred.push.activate_campaign` | private | sends_messages | inferred | Activate a push campaign |
| `inferred.push.bulk_delete_wonderpush_campaigns` | private | destructive | inferred | Delete several push campaigns at once |
| `inferred.push.delete_campaigns` | private | destructive | inferred | Delete push campaigns |
| `inferred.push.delete_push_template` | private | destructive | inferred | Delete a push notification template |
| `inferred.push.delete_wonderpush_campaign` | private | destructive | inferred | Delete a push notification campaign |
| `inferred.push.duplicate_campaign` | private | write | inferred | Duplicate a push campaign |
| `inferred.push.duplicate_push_template` | private | write | inferred | Duplicate a push notification template |
| `inferred.push.duplicate_wonderpush_campaign` | private | write | inferred | Duplicate a push notification campaign |
| `inferred.push.get_application` | private | read | inferred | Get a push application by id |
| `inferred.push.get_application_banner_info` | private | read | inferred | Get push settings banners |
| `inferred.push.get_organization_banner_info` | private | read | replayed | Get push banners for the campaign listing |
| `inferred.push.get_push_template` | private | read | inferred | Get a push notification template |
| `inferred.push.get_wonderpush_organization` | private | read | inferred | Get the push organization of the account |
| `inferred.push.list_campaigns` | private | read | inferred | List push campaigns |
| `inferred.push.list_push_templates` | private | read | inferred | List push notification templates |
| `inferred.push.open_wonderpush_dashboard_sso` | private | integration | inferred | Open the WonderPush dashboard through single sign-on |
| `inferred.push.query_application_stats_reports` | private | read | inferred | Query statistics of a push application |
| `inferred.push.query_stats_reports` | private | read | inferred | Query push statistics reports |
| `inferred.push.request_push_permission` | private | sends_messages | inferred | Request access to push notifications |
| `inferred.push.send_campaign_now` | private | sends_messages | inferred | Send a push campaign now |
| `inferred.push.set_wonderpush_campaign_state` | private | sends_messages | inferred | Activate or deactivate a push notification campaign |
| `inferred.push.suspend_campaign` | private | write | inferred | Suspend a push campaign |
| `inferred.push.update_campaign_languages` | private | write | inferred | Set the languages of a push campaign |
| `inferred.push.upload_application_image` | private | write | inferred | Upload a push application image |
| `inferred.push.validate_apns_credentials` | private | read | inferred | Validate iOS push (APNs) credentials |
| `inferred.push.webpush_activate_app` | private | write | inferred | Activate the web push app |
| `inferred.push.webpush_archive_campaigns` | private | write | inferred | Archive web push campaigns |
| `inferred.push.webpush_check_service_worker` | private | read | inferred | Check web push service worker installation |
| `inferred.push.webpush_count_recipients` | private | read | inferred | Count recipients of a web push selection |
| `inferred.push.webpush_create_campaign` | private | write | inferred | Create a web push campaign |
| `inferred.push.webpush_create_tracker_key` | private | write | inferred | Create the tracker key for web push |
| `inferred.push.webpush_delete_campaigns` | private | destructive | inferred | Delete web push campaigns |
| `inferred.push.webpush_duplicate_campaign` | private | write | inferred | Duplicate a web push campaign |
| `inferred.push.webpush_get_campaign` | private | read | inferred | Get a web push campaign |
| `inferred.push.webpush_get_client_info` | private | read | replayed | Get web push account info |
| `inferred.push.webpush_get_feature_toggles` | private | read | inferred | Get web push feature toggles |
| `inferred.push.webpush_get_impressions_quota` | private | read | inferred | Get web push impressions quota |
| `inferred.push.webpush_get_new_subscriber_count` | private | read | inferred | Get the web push subscriber count |
| `inferred.push.webpush_get_optin_settings` | private | read | inferred | Get web push opt-in prompt settings |
| `inferred.push.webpush_get_plugin_tracker_status` | private | read | inferred | Check the plugin tracker status (web push) |
| `inferred.push.webpush_get_tracker_status` | private | read | inferred | Check that the Brevo tracker is installed (web push) |
| `inferred.push.webpush_list_campaigns` | private | read | inferred | List web push campaigns |
| `inferred.push.webpush_list_contact_lists` | private | read | inferred | List contact lists for web push recipients |
| `inferred.push.webpush_list_segments` | private | read | inferred | List segments for web push recipients |
| `inferred.push.webpush_onboard_website` | private | write | inferred | Register a website for web push |
| `inferred.push.webpush_rename_campaign` | private | write | inferred | Rename a web push campaign |
| `inferred.push.webpush_save_campaign_design` | private | write | inferred | Save the design of a web push campaign |
| `inferred.push.webpush_save_campaign_recipients` | private | write | inferred | Set recipients of a web push campaign |
| `inferred.push.webpush_save_optin_settings` | private | write | inferred | Save web push opt-in prompt settings |
| `inferred.push.webpush_save_tracker_settings` | private | write | inferred | Save web push tracker settings |
| `inferred.push.webpush_schedule_campaign` | private | sends_messages | inferred | Schedule a web push campaign |
| `inferred.push.webpush_send_campaign_now` | private | sends_messages | inferred | Send a web push campaign now |
| `inferred.push.webpush_unarchive_campaigns` | private | write | inferred | Unarchive web push campaigns |
| `inferred.push.webpush_update_website` | private | write | inferred | Update web push website name and logo |
| `inferred.sms.archive_campaigns` | private | write | inferred | Archive or unarchive SMS campaigns |
| `inferred.sms.archive_rcs_campaigns` | private | write | inferred | Archive or unarchive RCS campaigns |
| `inferred.sms.block_transactional_sms` | private | write | inferred | Block a phone number from transactional SMS |
| `inferred.sms.check_url_reachable` | private | read | inferred | Check that a URL is reachable (sender registration form) |
| `inferred.sms.delete_sender_ids` | private | destructive | inferred | Delete SMS sender ID registrations |
| `inferred.sms.delete_sms_template` | private | destructive | inferred | Delete an SMS template |
| `inferred.sms.dismiss_sender_id_banner` | private | write | inferred | Dismiss the SMS sender ID compliance banner |
| `inferred.sms.download_campaign_report_pdf` | private | read | inferred | Download an SMS campaign report as PDF |
| `inferred.sms.download_rcs_campaign_report_pdf` | private | read | inferred | Download an RCS campaign report as PDF |
| `inferred.sms.duplicate_rcs_campaign` | private | write | inferred | Duplicate an RCS campaign |
| `inferred.sms.duplicate_sms_template` | private | write | inferred | Duplicate an SMS template |
| `inferred.sms.edit_submitted_sender_registration` | private | write | inferred | Edit a submitted sender ID registration |
| `inferred.sms.edit_toll_free_number_registration` | private | write | inferred | Edit a submitted toll-free number registration |
| `inferred.sms.export_rcs_campaign_report_csv` | private | read | inferred | Export an RCS campaign report to CSV |
| `inferred.sms.export_sms_campaign_report_csv` | private | read | inferred | Export an SMS campaign report to CSV |
| `inferred.sms.generate_toll_free_samples` | private | read | inferred | Generate sample messages for a toll-free number registration |
| `inferred.sms.get_campaign_bounce_reasons` | private | read | inferred | Get bounce or failure reasons of an SMS campaign |
| `inferred.sms.get_campaign_clicked_links` | private | read | inferred | Get clicked links of an SMS campaign |
| `inferred.sms.get_campaign_clicks_by_browser` | private | read | inferred | Get SMS campaign clicks by browser |
| `inferred.sms.get_campaign_clicks_by_country` | private | read | inferred | Get SMS campaign clicks by country |
| `inferred.sms.get_campaign_clicks_by_device` | private | read | inferred | Get SMS campaign clicks by device |
| `inferred.sms.get_campaign_clicks_geolocation` | private | read | inferred | Get SMS campaign click locations for the map |
| `inferred.sms.get_campaign_clicks_timeline` | private | read | inferred | Get the click timeline of an SMS campaign |
| `inferred.sms.get_campaign_conversions` | private | read | inferred | Get conversions attributed to an SMS campaign |
| `inferred.sms.get_campaign_report_details` | private | read | inferred | Get SMS campaign details for the report |
| `inferred.sms.get_campaign_report_recipient_lists` | private | read | inferred | Get recipient lists of an SMS campaign report |
| `inferred.sms.get_campaign_report_stats` | private | read | inferred | Get SMS campaign report statistics |
| `inferred.sms.get_campaigns_stats` | private | read | inferred | Get statistics of SMS campaigns |
| `inferred.sms.get_reports_plan_data` | private | read | inferred | Get plan data for SMS reports |
| `inferred.sms.get_sms_template` | private | read | inferred | Get an SMS template |
| `inferred.sms.get_transactional_sms_block_info` | private | read | inferred | Check whether a phone number is blocked for transactional SMS |
| `inferred.sms.list_other_registration_countries` | private | read | inferred | List other countries a sender registration can be reused for |
| `inferred.sms.list_sms_templates` | private | read | inferred | List SMS templates |
| `inferred.sms.mark_campaign_as_sent` | private | write | inferred | Mark an SMS campaign as sent |
| `inferred.sms.mark_rcs_campaign_as_sent` | private | write | inferred | Mark an RCS campaign as sent |
| `inferred.sms.requeue_campaign` | private | sends_messages | inferred | Re-queue an SMS campaign |
| `inferred.sms.requeue_rcs_campaign` | private | sends_messages | inferred | Re-queue an RCS campaign |
| `inferred.sms.suspend_campaign` | private | write | inferred | Suspend an SMS campaign |
| `inferred.sms.suspend_rcs_campaign` | private | write | inferred | Suspend an RCS campaign |
| `inferred.sms.track_compliance_event` | private | write | captured | Record an SMS compliance funnel event |
| `inferred.sms.unblock_transactional_sms` | private | write | inferred | Unblock a phone number for transactional SMS |
| `inferred.transactional_sms.blacklist_recipient` | private | write | inferred | Blocklist or un-blocklist an SMS recipient |
| `inferred.transactional_sms.block_recipient` | private | write | inferred | Block a transactional SMS recipient |
| `inferred.transactional_sms.complete_setup_wizard` | private | write | inferred | Mark the transactional SMS setup wizard as done |
| `inferred.transactional_sms.create_log_retention` | private | destructive | inferred | Create a transactional SMS log retention rule |
| `inferred.transactional_sms.delete_log` | private | destructive | inferred | Delete a transactional SMS log |
| `inferred.transactional_sms.delete_log_retention` | private | destructive | inferred | Remove the transactional SMS log retention rule |
| `inferred.transactional_sms.export_logs_csv` | private | read | inferred | Export transactional SMS logs to CSV |
| `inferred.transactional_sms.get_log_retention` | private | read | inferred | Get transactional SMS log retention rule |
| `inferred.transactional_sms.get_message_event_history` | private | read | inferred | Get the event history of a transactional SMS |
| `inferred.transactional_sms.get_realtime_stats_by_minute` | private | read | inferred | Get real-time transactional SMS stats per minute |
| `inferred.transactional_sms.get_realtime_stats_by_second` | private | read | inferred | Get real-time transactional SMS stats per second |
| `inferred.transactional_sms.get_recipient_details` | private | read | inferred | Get a transactional SMS recipient |
| `inferred.transactional_sms.get_recipient_stats` | private | read | inferred | Get transactional SMS statistics of a recipient |
| `inferred.transactional_sms.resend_sms` | private | sends_messages | inferred | Resend a transactional SMS |
| `inferred.transactional_sms.unblock_contact` | private | destructive | inferred | Unblock a transactional SMS contact |
| `inferred.transactional_sms.update_log_retention` | private | destructive | inferred | Update the transactional SMS log retention rule |
| `inferred.transactional_sms.update_settings` | private | write | inferred | Update transactional SMS settings |
| `inferred.wallet.activate_campaign` | private | sends_messages | inferred | Activate a wallet campaign |
| `inferred.wallet.bulk_delete_campaigns` | private | destructive | inferred | Delete several wallet campaigns |
| `inferred.wallet.delete_campaign` | private | destructive | inferred | Delete a wallet campaign |
| `inferred.wallet.duplicate_campaign` | private | write | inferred | Duplicate a wallet campaign |
| `inferred.wallet.list_campaigns` | private | read | inferred | List wallet campaigns |
| `inferred.wallet.send_campaign_now` | private | sends_messages | inferred | Send a wallet campaign now |
| `inferred.wallet.suspend_campaign` | private | write | inferred | Suspend a wallet campaign |
| `inferred.whatsapp.connect_business_account` | private | integration | inferred | Connect a WhatsApp Business account with a Facebook token |
| `inferred.whatsapp.create_template` | private | write | inferred | Create a WhatsApp template |
| `inferred.whatsapp.delete_campaigns` | private | destructive | inferred | Delete WhatsApp campaigns |
| `inferred.whatsapp.delete_templates` | private | destructive | inferred | Delete WhatsApp templates |
| `inferred.whatsapp.deregister_phone_number` | private | destructive | inferred | Disconnect a WhatsApp phone number |
| `inferred.whatsapp.duplicate_campaign` | private | write | inferred | Duplicate a WhatsApp campaign |
| `inferred.whatsapp.duplicate_template` | private | write | inferred | Duplicate a WhatsApp template |
| `inferred.whatsapp.enable_marketing_messages_lite` | private | write | inferred | Enable Marketing Messages Lite for a WhatsApp business |
| `inferred.whatsapp.export_campaign_stats_csv` | private | read | inferred | Export WhatsApp campaign statistics to CSV |
| `inferred.whatsapp.list_campaigns_light` | private | read | inferred | List WhatsApp campaigns (light) |
| `inferred.whatsapp.requeue_campaign` | private | sends_messages | inferred | Resume (re-queue) a WhatsApp campaign |
| `inferred.whatsapp.resend_phone_verification_code` | private | sends_messages | inferred | Send a WhatsApp phone verification code |
| `inferred.whatsapp.start_phone_verification` | private | sends_messages | inferred | Start WhatsApp phone number verification |
| `inferred.whatsapp.suspend_campaign` | private | write | inferred | Suspend a WhatsApp campaign |
| `inferred.whatsapp.verify_phone_code` | private | write | inferred | Verify a WhatsApp phone number with its code |
| `sms_whatsapp_push.connect_whatsapp_business_account` | private | integration | inferred | Connect a WhatsApp Business account with a Facebook token |
| `sms_whatsapp_push.count_sms_recipients` | private | read | verified | Count SMS campaign recipients |
| `sms_whatsapp_push.create_push_application` | private | write | captured | Create the push application |
| `sms_whatsapp_push.create_sms_campaign` | private | write | verified | Create an SMS campaign draft |
| `sms_whatsapp_push.create_whatsapp_template` | private | write | inferred | Create a WhatsApp template |
| `sms_whatsapp_push.delete_sms_campaigns` | private | destructive | verified | Delete SMS campaigns |
| `sms_whatsapp_push.delete_sms_sender_ids` | private | destructive | inferred | Delete SMS sender ID requests |
| `sms_whatsapp_push.delete_whatsapp_campaigns` | private | destructive | inferred | Delete WhatsApp campaigns |
| `sms_whatsapp_push.delete_whatsapp_templates` | private | destructive | inferred | Delete WhatsApp templates |
| `sms_whatsapp_push.disconnect_whatsapp_phone_number` | private | destructive | inferred | Disconnect a WhatsApp phone number |
| `sms_whatsapp_push.duplicate_sms_campaign` | private | write | verified | Duplicate an SMS campaign |
| `sms_whatsapp_push.duplicate_whatsapp_template` | private | write | inferred | Duplicate a WhatsApp template |
| `sms_whatsapp_push.enable_whatsapp_marketing_messages_lite` | private | write | inferred | Enable Marketing Messages Lite for a WhatsApp business |
| `sms_whatsapp_push.get_sender_id_status` | private | read | verified | Get SMS sender ID summary |
| `sms_whatsapp_push.get_sms_account_details` | private | read | verified | Get SMS marketing account flags |
| `sms_whatsapp_push.get_sms_campaign` | private | read | verified | Get an SMS campaign |
| `sms_whatsapp_push.get_sms_campaign_config` | private | read | verified | Get SMS campaign client config |
| `sms_whatsapp_push.get_sms_compliance_status` | private | read | verified | Get SMS sending setup status |
| `sms_whatsapp_push.get_sms_creation_flow` | private | read | verified | Get SMS campaign creation flow settings |
| `sms_whatsapp_push.get_sms_link_subdomain` | private | read | verified | Get SMS short-link subdomain |
| `sms_whatsapp_push.get_sms_recipient_breakdown` | private | read | verified | Get SMS recipient and credit breakdown |
| `sms_whatsapp_push.get_sms_sender_id_request` | private | read | verified | Get an SMS sender ID request |
| `sms_whatsapp_push.get_sms_sender_registration_form` | private | read | verified | Get the SMS sender ID form for a country |
| `sms_whatsapp_push.get_transactional_sms_realtime_activity` | private | read | verified | Get transactional SMS real-time activity |
| `sms_whatsapp_push.get_transactional_sms_realtime_totals` | private | read | verified | Get transactional SMS real-time totals |
| `sms_whatsapp_push.get_transactional_sms_setup_status` | private | read | verified | Get transactional SMS setup status |
| `sms_whatsapp_push.get_transactional_sms_statistics` | private | read | verified | Get transactional SMS statistics |
| `sms_whatsapp_push.get_web_push_client_config` | private | read | verified | Get web push onboarding status |
| `sms_whatsapp_push.get_whatsapp_client_info` | private | read | verified | Get WhatsApp account info |
| `sms_whatsapp_push.get_whatsapp_config` | private | read | verified | Get WhatsApp account configuration |
| `sms_whatsapp_push.get_whatsapp_upsell_eligibility` | private | read | verified | Check eligibility for the WhatsApp promotion banner |
| `sms_whatsapp_push.list_blocked_shortener_domains` | private | read | verified | List third-party link shortener domains |
| `sms_whatsapp_push.list_push_applications` | private | read | verified | List push applications |
| `sms_whatsapp_push.list_push_campaigns` | private | read | verified | List push notification campaigns |
| `sms_whatsapp_push.list_sms_campaigns` | private | read | verified | List SMS campaigns |
| `sms_whatsapp_push.list_sms_registration_countries` | private | read | verified | List SMS sender registration countries |
| `sms_whatsapp_push.list_sms_sender_ids` | private | read | verified | List SMS sender ID requests |
| `sms_whatsapp_push.list_transactional_sms_blocked_contacts` | private | read | verified | List blocked transactional SMS numbers |
| `sms_whatsapp_push.list_transactional_sms_tags` | private | read | verified | List transactional SMS tags |
| `sms_whatsapp_push.list_verified_sender_ids` | private | read | verified | List approved SMS sender IDs |
| `sms_whatsapp_push.list_whatsapp_business_accounts` | private | read | verified | List connected WhatsApp Business accounts |
| `sms_whatsapp_push.list_whatsapp_campaigns` | private | read | verified | List WhatsApp campaigns |
| `sms_whatsapp_push.list_whatsapp_templates` | private | read | verified | List WhatsApp templates |
| `sms_whatsapp_push.move_sms_campaign_to_folder` | private | write | inferred | Move an SMS campaign to a folder |
| `sms_whatsapp_push.rename_sms_campaign` | private | write | verified | Rename an SMS campaign |
| `sms_whatsapp_push.resume_whatsapp_campaign` | private | sends_messages | inferred | Resume (re-queue) a WhatsApp campaign |
| `sms_whatsapp_push.save_sms_sender_id_draft` | private | write | verified | Save an SMS sender ID request as draft |
| `sms_whatsapp_push.search_transactional_sms_logs` | private | read | verified | Search transactional SMS logs |
| `sms_whatsapp_push.set_push_frequency_caps` | private | write | replayed | Set push frequency caps |
| `sms_whatsapp_push.set_push_tracking_and_contact_sync` | private | write | replayed | Set push tracker integration and contact sync |
| `sms_whatsapp_push.set_push_utm_parameters` | private | write | replayed | Set push UTM parameters |
| `sms_whatsapp_push.start_whatsapp_phone_verification` | private | sends_messages | inferred | Start WhatsApp phone number verification |
| `sms_whatsapp_push.suspend_whatsapp_campaign` | private | write | inferred | Suspend a WhatsApp campaign |
| `sms_whatsapp_push.tag_sms_campaign` | private | write | inferred | Assign tags to an SMS campaign |
| `sms_whatsapp_push.update_push_web_settings` | private | write | replayed | Update push website name and subscription prompts |
| `sms_whatsapp_push.update_sms_campaign_content` | private | write | verified | Edit SMS campaign message |
| `sms_whatsapp_push.update_sms_campaign_recipients` | private | write | verified | Set SMS campaign recipients |
| `sms_whatsapp_push.update_sms_sender_id_draft` | private | write | verified | Edit an SMS sender ID draft |
| `sms_whatsapp_push.verify_whatsapp_phone_code` | private | write | inferred | Verify a WhatsApp phone number with its code |
| `api.create_sms_campaign` | public | write | verified | Creates an SMS campaign |
| `api.create_whats_app_campaign` | public | write | documented | Create and Send a WhatsApp campaign |
| `api.create_whats_app_template` | public | write | documented | Create a WhatsApp template |
| `api.delete_sms_campaign` | public | destructive | verified | Delete an SMS campaign |
| `api.delete_whats_app_campaign` | public | destructive | documented | Delete a WhatsApp campaign |
| `api.get_s_m_s_templates` | public | read | verified | Return all your created SMS templates |
| `api.get_sms_campaign` | public | read | verified | Get an SMS campaign |
| `api.get_sms_campaigns` | public | read | verified | Returns the information for all your created SMS campaigns |
| `api.get_sms_events` | public | read | verified | Get all your SMS activity (unaggregated events) |
| `api.get_transac_aggregated_sms_report` | public | read | verified | Get your SMS activity aggregated over a period of time |
| `api.get_transac_sms_report` | public | read | verified | Get your SMS activity aggregated per day |
| `api.get_whats_app_campaign` | public | read | documented | Get a WhatsApp campaign |
| `api.get_whats_app_campaigns` | public | read | documented | Return all your created WhatsApp campaigns |
| `api.get_whats_app_config` | public | read | documented | Get your WhatsApp API account information |
| `api.get_whats_app_templates` | public | read | documented | Return all your created WhatsApp templates |
| `api.get_whatsapp_event_report` | public | read | verified | Get all your WhatsApp activity (unaggregated events) |
| `api.request_sms_recipient_export` | public | write | documented | Export an SMS campaign's recipients |
| `api.send_async_transactional_sms` | public | write | documented | Send SMS message asynchronously to a mobile number |
| `api.send_sms_campaign_now` | public | sends_messages | documented | Send your SMS campaign immediately |
| `api.send_sms_report` | public | sends_messages | documented | Send an SMS campaign's report |
| `api.send_test_sms` | public | sends_messages | documented | Send a test SMS campaign |
| `api.send_transac_sms` | public | sends_messages | documented | Send SMS message to a mobile number |
| `api.send_whats_app_template_approval` | public | write | documented | Send your WhatsApp template for approval |
| `api.send_whatsapp_message` | public | sends_messages | documented | Send a WhatsApp message |
| `api.update_sms_campaign` | public | write | verified | Update an SMS campaign |
| `api.update_sms_campaign_status` | public | write | verified | Update a campaign's status |
| `api.update_whats_app_campaign` | public | write | documented | Update a WhatsApp campaign |

## Sales CRM (155)

| id | surface | kind | status | name |
|---|---|---|---|---|
| `crm.add_note` | private | write | verified | Add a note to a deal, company or contact |
| `crm.complete_crm_onboarding` | private | write | captured | Complete Sales CRM onboarding |
| `crm.complete_task` | private | write | verified | Mark a task as done (or reopen it) |
| `crm.count_deals_by_stage` | private | read | verified | Count deals per stage |
| `crm.create_attribute` | private | write | verified | Create a deal or company attribute |
| `crm.create_company` | private | write | verified | Create a company |
| `crm.create_deal` | private | write | verified | Create a deal |
| `crm.create_pipeline` | private | write | inferred | Create a deal pipeline |
| `crm.create_task` | private | write | verified | Create a task |
| `crm.delete_attribute` | private | destructive | verified | Delete a deal or company attribute |
| `crm.delete_company` | private | destructive | verified | Delete a company |
| `crm.delete_deal` | private | destructive | verified | Delete a deal |
| `crm.delete_note` | private | destructive | verified | Delete a note |
| `crm.delete_pipeline` | private | destructive | inferred | Delete a pipeline |
| `crm.delete_task` | private | destructive | verified | Delete a task |
| `crm.find_duplicate_companies` | private | read | verified | Find companies by name or domain (duplicate check) |
| `crm.get_api_rate_limit_status` | private | read | verified | Get CRM rate limit status |
| `crm.get_attribute_group_layout` | private | read | verified | Get details-page attribute groups |
| `crm.get_company` | private | read | verified | Get a company |
| `crm.get_company_record` | private | read | verified | Get a company with associations (unified objects) |
| `crm.get_company_timeline` | private | read | verified | Get company activity timeline |
| `crm.get_custom_objects_access` | private | read | verified | Get custom objects access for the user |
| `crm.get_deal` | private | read | verified | Get a deal with associations |
| `crm.get_deal_timeline` | private | read | verified | Get deal activity timeline |
| `crm.get_my_crm_settings` | private | read | verified | Get my CRM user settings |
| `crm.get_objects_plan` | private | read | verified | Get custom objects plan |
| `crm.get_organization_config` | private | read | verified | Get CRM organization config |
| `crm.get_organization_info` | private | read | verified | Get CRM organization info |
| `crm.get_pipelines_and_deal_config` | private | read | verified | Get pipelines, stages and deal configuration |
| `crm.get_sales_plan_info` | private | read | verified | Get Sales CRM plan and limits |
| `crm.get_task` | private | read | verified | Get a task |
| `crm.get_tickets_access` | private | read | verified | Get ticketing access info |
| `crm.list_attribute_rules` | private | read | verified | List stage rules (important/required attributes) |
| `crm.list_companies` | private | read | verified | List companies |
| `crm.list_company_contacts` | private | read | verified | List contacts linked to a company |
| `crm.list_crm_attributes` | private | read | verified | List CRM attributes (deals and companies) |
| `crm.list_crm_contact_attributes` | private | read | verified | List contact attributes as seen by the CRM |
| `crm.list_crm_users` | private | read | verified | List CRM users |
| `crm.list_deal_attributes` | private | read | verified | List deal attributes |
| `crm.list_deals` | private | read | verified | List deals |
| `crm.list_saved_views` | private | read | verified | List saved views |
| `crm.list_task_types` | private | read | verified | List task types |
| `crm.list_tasks` | private | read | verified | List tasks |
| `crm.mark_deal_lost` | private | write | verified | Mark a deal as lost |
| `crm.mark_deal_won` | private | write | verified | Mark a deal as won |
| `crm.move_deal_stage` | private | write | verified | Move deals to another stage |
| `crm.reopen_deal` | private | write | verified | Reopen a closed deal |
| `crm.search_contacts` | private | read | verified | Search contacts (CRM picker) |
| `crm.set_company_contacts` | private | write | verified | Link contacts to a company |
| `crm.set_deal_currency` | private | write | verified | Set default deal currency |
| `crm.update_attribute` | private | write | verified | Rename a deal or company attribute |
| `crm.update_company` | private | write | verified | Edit company attributes |
| `crm.update_deal` | private | write | verified | Edit deal attributes |
| `crm.update_note` | private | write | verified | Edit or pin a note |
| `crm.update_pipeline` | private | write | inferred | Rename a pipeline or edit its stages |
| `crm.update_task` | private | write | verified | Edit a task |
| `inferred.crm.add_deal_currency` | private | write | inferred | Add a currency with its exchange rate |
| `inferred.crm.chat_about_deal_insight` | private | write | inferred | Ask the AI about a deal or pipeline insight |
| `inferred.crm.check_crm_database` | private | read | replayed | Check that the CRM database exists |
| `inferred.crm.complete_company_in_mission` | private | write | inferred | Remove a company from an AI sales mission |
| `inferred.crm.confirm_import` | private | write | inferred | Start a CRM import |
| `inferred.crm.count_deals_by_attribute_value` | private | read | inferred | Count deals per value of an attribute |
| `inferred.crm.create_contact_from_crm` | private | write | inferred | Create a contact from a CRM form |
| `inferred.crm.create_crm_database` | private | write | inferred | Create the CRM database |
| `inferred.crm.create_deal_attribute_rules` | private | write | inferred | Create deal stage rules |
| `inferred.crm.create_pipeline` | private | write | inferred | Create a deal pipeline |
| `inferred.crm.create_system_attributes` | private | write | inferred | Create missing system deal attributes |
| `inferred.crm.delete_file` | private | destructive | inferred | Delete a CRM file |
| `inferred.crm.delete_pipeline` | private | destructive | inferred | Delete a deal pipeline |
| `inferred.crm.dismiss_import_hub_tips` | private | write | inferred | Dismiss the import hub tips |
| `inferred.crm.download_file` | private | read | inferred | Download a CRM file |
| `inferred.crm.download_import_error_file` | private | read | inferred | Download the error file of a CRM import |
| `inferred.crm.download_import_source_file` | private | read | inferred | Download the file of a CRM import |
| `inferred.crm.enroll_contacts_in_mission` | private | write | inferred | Enroll contacts in an AI sales mission |
| `inferred.crm.get_ai_summary` | private | read | inferred | Get the AI summary of a contact or company |
| `inferred.crm.get_contact_action_summary` | private | read | inferred | Get the AI assistant's planned actions for a contact |
| `inferred.crm.get_crm_config` | private | read | inferred | Get CRM configuration |
| `inferred.crm.get_csrf_token` | private | read | replayed | Get a CSRF token for a CRM form |
| `inferred.crm.get_default_pipeline` | private | read | inferred | Get the default pipeline |
| `inferred.crm.get_import_progress` | private | read | inferred | Get the progress of running CRM imports |
| `inferred.crm.get_import_report` | private | read | inferred | Get a CRM import report |
| `inferred.crm.get_user_reminder_settings` | private | read | replayed | Get a user's CRM notification settings |
| `inferred.crm.link_unlink_company_deals` | private | write | inferred | Link or unlink deals of a company |
| `inferred.crm.link_unlink_contact_companies` | private | write | inferred | Link or unlink companies on a contact |
| `inferred.crm.list_available_phone_lines` | private | read | inferred | List phone lines available for calls |
| `inferred.crm.list_import_attributes` | private | read | inferred | List attributes available for import mapping |
| `inferred.crm.list_minimal_companies` | private | read | inferred | List companies in minimal form |
| `inferred.crm.list_missions` | private | read | inferred | List AI sales missions |
| `inferred.crm.list_pipeline_templates` | private | read | replayed | List pipeline templates |
| `inferred.crm.log_crm_event` | private | write | captured | Log a CRM analytics event |
| `inferred.crm.mark_welcome_done` | private | write | captured | Mark the CRM welcome screen as done |
| `inferred.crm.merge_companies` | private | destructive | inferred | Merge two companies |
| `inferred.crm.preview_company_merge` | private | read | inferred | Preview a company merge |
| `inferred.crm.regenerate_ai_summary` | private | write | inferred | Regenerate the AI summary of a contact or company |
| `inferred.crm.remove_contact_from_mission` | private | write | inferred | Remove a contact from an AI sales mission |
| `inferred.crm.save_deal_card_view` | private | write | inferred | Choose the attributes shown on deal cards |
| `inferred.crm.save_pipeline_attribute_visibility` | private | write | inferred | Choose which deal attributes a pipeline shows |
| `inferred.crm.save_push_subscription` | private | write | inferred | Register browser push for CRM reminders |
| `inferred.crm.search_companies` | private | read | inferred | Search companies (POST variant) |
| `inferred.crm.send_ai_summary_feedback` | private | write | inferred | Rate an AI summary |
| `inferred.crm.sync_attribute_translations` | private | write | captured | Sync CRM attribute translations |
| `inferred.crm.toggle_estimated_revenue` | private | write | inferred | Turn estimated revenue on or off |
| `inferred.crm.update_deal_attribute_rules` | private | write | inferred | Update deal stage rules |
| `inferred.crm.update_deal_form_attributes` | private | write | inferred | Configure the create-deal form of a pipeline |
| `inferred.crm.update_exchange_rate` | private | write | inferred | Update a currency exchange rate |
| `inferred.crm.update_my_notification_settings` | private | write | inferred | Update my CRM notification settings |
| `inferred.crm.update_onboarding_stepper` | private | write | captured | Update the CRM getting-started checklist |
| `inferred.crm.update_pipeline` | private | write | inferred | Update a deal pipeline |
| `inferred.crm.upload_import_file` | private | write | inferred | Upload a file to import deals, companies or notes |
| `inferred.sales_crm.get_mailbox_email_template` | private | read | inferred | Get a sales mailbox email template |
| `inferred.sales_crm.list_connected_mailboxes` | private | read | inferred | List connected mailboxes |
| `inferred.sales_crm.list_default_mailboxes` | private | read | inferred | List default mailboxes |
| `inferred.sales_crm.send_test_mailbox_email` | private | sends_messages | inferred | Send a test one-to-one email from a connected mailbox |
| `api.batch_delete_object_records` | public | write | documented | Delete multiple object records (up to 1000) asynchronously |
| `api.create_a_company` | public | write | verified | Create a company |
| `api.create_a_company_deal_attribute` | public | write | verified | Create a company/deal attribute |
| `api.create_a_deal` | public | write | verified | Create a deal |
| `api.create_a_note` | public | write | verified | Create a note |
| `api.create_a_task` | public | write | verified | Create a task |
| `api.delete_a_company` | public | destructive | verified | Delete a company |
| `api.delete_a_deal` | public | destructive | verified | Delete a deal |
| `api.delete_a_file` | public | destructive | verified | Delete a file |
| `api.delete_a_note` | public | destructive | verified | Delete a note |
| `api.delete_a_task` | public | destructive | verified | Delete a task |
| `api.delete_crm_attributes_id` | public | destructive | verified | Delete an attribute |
| `api.download_a_file` | public | read | verified | Download a file |
| `api.get_a_company` | public | read | verified | Get a company |
| `api.get_a_deal` | public | read | verified | Get a deal |
| `api.get_a_note` | public | read | verified | Get a note |
| `api.get_a_pipeline` | public | read | verified | Get a pipeline |
| `api.get_a_task` | public | read | verified | Get a task |
| `api.get_all_companies` | public | read | verified | Get all Companies |
| `api.get_all_deals` | public | read | documented | Get all deals |
| `api.get_all_files` | public | read | verified | Get all files |
| `api.get_all_notes` | public | read | verified | Get all notes |
| `api.get_all_pipelines` | public | read | verified | Get all pipelines |
| `api.get_all_task_types` | public | read | verified | Get all task types |
| `api.get_all_tasks` | public | read | documented | Get all tasks |
| `api.get_associated_records` | public | read | documented | Get the records associated with an object record |
| `api.get_company_attributes` | public | read | verified | Get company attributes |
| `api.get_deal_attributes` | public | read | verified | Get deal attributes |
| `api.get_file_details` | public | read | verified | Get file details |
| `api.get_pipeline_stages` | public | read | verified | Get pipeline stages |
| `api.getrecords` | public | read | documented | Get the list of object records and total records count for an object. |
| `api.import_companies_creation_and_updation` | public | write | verified | Import companies(creation and updation) |
| `api.import_deals_creation_and_updation` | public | write | verified | Import deals(creation and updation) |
| `api.link_and_unlink_a_deal_with_contacts_and_companies` | public | write | verified | Link and Unlink a deal with contacts and companies |
| `api.link_and_unlink_company_with_contact_and_deal` | public | write | verified | Link and Unlink company with contact and deal |
| `api.patch_crm_attributes_id` | public | write | verified | Update an attribute |
| `api.update_a_company` | public | write | verified | Update a company |
| `api.update_a_deal` | public | write | verified | Update a deal |
| `api.update_a_note` | public | write | verified | Update a note |
| `api.update_a_task` | public | write | verified | Update a task |
| `api.upload_a_file` | public | write | verified | Upload a file |
| `api.upsertrecords` | public | write | documented | Create/Update object records in bulk |

## Templates, media and brand (142)

| id | surface | kind | status | name |
|---|---|---|---|---|
| `inferred.asset_sharing.apply_shared_asset_update` | private | write | inferred | Apply or detach a shared asset update |
| `inferred.asset_sharing.mark_shared_assets_notified` | private | write | inferred | Mark shared-asset notifications as seen |
| `inferred.asset_sharing.preview_shared_asset_update` | private | read | inferred | Preview a pending update of a shared asset |
| `inferred.templates.check_template_syntax` | private | read | inferred | Check the template syntax of a message |
| `inferred.templates.delete_brand` | private | destructive | inferred | Delete the brand of the brand library |
| `inferred.templates.delete_brand_social_icon` | private | destructive | inferred | Delete a custom social media icon of the brand |
| `inferred.templates.delete_folder` | private | destructive | inferred | Delete a campaign/template folder |
| `inferred.templates.fetch_brand_from_website` | private | write | inferred | Fetch brand assets from a website |
| `inferred.templates.get_canva_integration` | private | read | inferred | Get the Canva integration of the media library |
| `inferred.templates.get_data_feed_variable_schema` | private | read | inferred | Get the variable schema of data feeds |
| `inferred.templates.get_event_sample_data` | private | read | inferred | Get the latest data of an event for preview |
| `inferred.templates.get_folder_by_id` | private | read | inferred | Get a folder by id |
| `inferred.templates.get_remote_image_size` | private | read | inferred | Get the file size of a remote image |
| `inferred.templates.get_saved_template_html` | private | read | inferred | Get the HTML of a saved email template |
| `inferred.templates.get_template_preview_html` | private | read | inferred | Get the rendered preview of a basic layout template |
| `inferred.templates.get_template_translation_status` | private | read | inferred | Get the translation status of an email template |
| `inferred.templates.get_template_version_preview` | private | read | inferred | Get the preview of an email template |
| `inferred.templates.import_canva_design` | private | integration | inferred | Import a Canva design into the media library |
| `inferred.templates.list_canva_design_pages` | private | read | inferred | List the pages of a Canva design |
| `inferred.templates.list_canva_designs` | private | read | inferred | List Canva designs |
| `inferred.templates.list_template_tags` | private | read | inferred | List email template categories |
| `inferred.templates.move_folder` | private | write | inferred | Move a folder into another folder |
| `inferred.templates.move_items_to_folder` | private | write | inferred | Move campaigns or templates to another folder |
| `inferred.templates.proxy_remote_image` | private | read | inferred | Fetch a remote image through the media library proxy |
| `inferred.templates.register_giphy_download` | private | read | inferred | Register the use of a Giphy GIF |
| `inferred.templates.register_pexels_download` | private | read | inferred | Register the use of a Pexels stock photo |
| `inferred.templates.rename_folder` | private | write | inferred | Rename a campaign/template folder |
| `inferred.templates.reset_template_design` | private | destructive | inferred | Reset the design of an email template |
| `inferred.templates.resolve_tag_ids` | private | read | inferred | Resolve tag names to tag ids |
| `inferred.templates.run_ai_text_action` | private | read | inferred | Generate or rewrite message text with the AI assistant |
| `inferred.templates.save_brand_social_icons` | private | write | inferred | Add or update a custom social media icon of the brand |
| `inferred.templates.search_giphy_gifs` | private | read | inferred | Search GIFs (Giphy) for the media library |
| `inferred.templates.translate_template_with_ai` | private | write | inferred | Translate an email template into other languages with AI |
| `inferred.templates.update_tag` | private | write | inferred | Edit a tag |
| `inferred.templates.upload_template_attachment` | private | write | inferred | Upload an attachment to an email template |
| `templates_content.activate_templates` | private | write | verified | Activate email templates |
| `templates_content.add_custom_font` | private | write | verified | Add a custom web font |
| `templates_content.add_custom_utm_parameter` | private | write | inferred | Add a custom UTM parameter |
| `templates_content.add_templates_to_folder` | private | write | inferred | Add templates to a folder |
| `templates_content.create_data_feed` | private | write | inferred | Create a data feed |
| `templates_content.create_media_folder` | private | write | verified | Create a media folder |
| `templates_content.create_tag` | private | write | inferred | Create a tag |
| `templates_content.create_tag_group` | private | write | inferred | Create a tag group |
| `templates_content.create_template` | private | write | verified | Create an email template |
| `templates_content.create_template_folder` | private | write | inferred | Create a template folder |
| `templates_content.deactivate_templates` | private | write | verified | Deactivate email templates |
| `templates_content.delete_data_feed` | private | destructive | inferred | Delete a data feed |
| `templates_content.delete_media_file` | private | destructive | verified | Delete a media file |
| `templates_content.delete_media_folder` | private | destructive | verified | Delete a media folder with its images |
| `templates_content.delete_tag` | private | destructive | inferred | Delete a tag |
| `templates_content.delete_tag_group` | private | destructive | inferred | Delete a tag group |
| `templates_content.delete_templates` | private | destructive | verified | Delete email templates |
| `templates_content.delete_web_font` | private | destructive | verified | Delete a web font |
| `templates_content.duplicate_templates` | private | write | verified | Duplicate email templates |
| `templates_content.edit_media_image_ai` | private | write | verified | Enhance an image with AI |
| `templates_content.generate_inbox_previews` | private | write | verified | Generate inbox (email client) previews |
| `templates_content.generate_media_image_ai` | private | write | verified | Generate an image with AI |
| `templates_content.generate_template_translation` | private | write | inferred | Generate a template translation (AI) |
| `templates_content.get_brand` | private | read | verified | Get the brand kit |
| `templates_content.get_brand_account` | private | read | verified | Get brand account details |
| `templates_content.get_data_feed` | private | read | inferred | Get a data feed |
| `templates_content.get_design` | private | read | verified | Get a template's drag & drop design |
| `templates_content.get_editor_account` | private | read | verified | Get editor account info (userHash) |
| `templates_content.get_feeds_permission` | private | read | verified | Get data feed availability |
| `templates_content.get_gallery_template_design` | private | read | verified | Get a gallery template's design |
| `templates_content.get_gallery_template_html` | private | read | verified | Get a gallery template's HTML |
| `templates_content.get_inbox_preview_status` | private | read | verified | Get inbox preview availability |
| `templates_content.get_inbox_previews` | private | read | verified | Get inbox preview results |
| `templates_content.get_media_library_settings` | private | read | verified | Get media library account settings |
| `templates_content.get_media_space_usage` | private | read | verified | Get media library storage usage |
| `templates_content.get_shared_template` | private | read | verified | Open a shared template |
| `templates_content.get_tags_config` | private | read | verified | Get tag settings |
| `templates_content.get_template` | private | read | verified | Get an email template |
| `templates_content.get_template_content` | private | read | verified | Get a template's HTML content |
| `templates_content.get_template_folder_assignment` | private | read | verified | Get the folder of templates |
| `templates_content.get_template_share_link` | private | read | verified | Get a template share link |
| `templates_content.get_template_summary` | private | read | verified | Get a template summary with content |
| `templates_content.get_template_tags` | private | read | inferred | Get the tags of templates |
| `templates_content.get_upgrade_flags` | private | read | verified | Get tag and folder upgrade flags |
| `templates_content.get_utm_settings` | private | read | verified | Get UTM tracking settings |
| `templates_content.import_media_file_from_url` | private | write | verified | Import an image from a URL |
| `templates_content.import_shared_template` | private | write | verified | Import a shared template |
| `templates_content.list_brand_social_icons` | private | read | verified | List brand social icons |
| `templates_content.list_campaign_designs` | private | read | verified | List email campaign designs to reuse |
| `templates_content.list_data_feeds` | private | read | inferred | List data feeds |
| `templates_content.list_editor_blocks` | private | read | verified | List drag & drop editor blocks |
| `templates_content.list_feed_contact_attributes` | private | read | inferred | List contact attributes for personalized feeds |
| `templates_content.list_gallery_categories` | private | read | verified | List gallery template categories |
| `templates_content.list_gallery_templates` | private | read | verified | List ready-to-use gallery templates |
| `templates_content.list_layout_templates` | private | read | verified | List basic layout templates |
| `templates_content.list_media_files` | private | read | verified | List media library files |
| `templates_content.list_media_folders` | private | read | verified | List media library folders |
| `templates_content.list_profile_forms` | private | read | verified | List profile update forms |
| `templates_content.list_saved_designs` | private | read | verified | List saved template designs |
| `templates_content.list_saved_sections` | private | read | verified | List saved sections |
| `templates_content.list_senders` | private | read | verified | List active senders |
| `templates_content.list_tags` | private | read | verified | List tags |
| `templates_content.list_template_folders` | private | read | verified | List template folders |
| `templates_content.list_templates` | private | read | verified | List email templates |
| `templates_content.list_test_emails` | private | read | verified | List test recipients |
| `templates_content.list_web_fonts` | private | read | verified | List installed web fonts |
| `templates_content.move_media_file` | private | write | verified | Move a media file to a folder |
| `templates_content.move_tags` | private | write | inferred | Move tags to a group |
| `templates_content.parse_font_css` | private | read | verified | Parse a custom font CSS link |
| `templates_content.preview_data_feed` | private | read | inferred | Preview a data feed |
| `templates_content.preview_template` | private | read | verified | Preview a template |
| `templates_content.remove_templates_from_folder` | private | write | inferred | Remove templates from a folder |
| `templates_content.rename_media_file` | private | write | verified | Rename a media file |
| `templates_content.rename_media_folder` | private | write | verified | Rename a media folder |
| `templates_content.rename_tag_group` | private | write | inferred | Rename a tag group |
| `templates_content.save_brand` | private | write | verified | Save the brand kit |
| `templates_content.save_design` | private | write | verified | Save a template's drag & drop design |
| `templates_content.save_design_as_template` | private | write | verified | Save a design as a new template |
| `templates_content.save_template_html` | private | write | verified | Save a template's HTML content |
| `templates_content.search_google_fonts` | private | read | verified | Search Google web fonts |
| `templates_content.search_preview_contacts` | private | read | verified | Search contacts to preview as |
| `templates_content.search_stock_images` | private | read | verified | Search stock images |
| `templates_content.send_test_template` | private | sends_messages | verified | Send a test of a template |
| `templates_content.set_brand_website` | private | write | verified | Set the brand website |
| `templates_content.set_google_fonts` | private | write | verified | Set installed Google fonts |
| `templates_content.set_template_tags` | private | write | inferred | Assign tags to templates |
| `templates_content.set_utm_tracking` | private | write | verified | Turn UTM tracking on or off |
| `templates_content.sort_tag_groups` | private | write | inferred | Reorder tag groups |
| `templates_content.update_data_feed` | private | write | inferred | Update a data feed |
| `templates_content.update_template` | private | write | verified | Update email template settings |
| `templates_content.update_utm_parameter` | private | write | verified | Edit or enable a UTM parameter |
| `templates_content.upload_media_file` | private | write | verified | Upload an image to the media library |
| `templates_content.validate_sender` | private | read | verified | Check a sender's deliverability |
| `api.create_external_feed` | public | write | documented | Create external feed |
| `api.delete_external_feed` | public | destructive | documented | Delete external feed |
| `api.get_all_external_feeds` | public | read | documented | Get all external feeds |
| `api.get_external_feed_by_u_u_i_d` | public | read | documented | Get external feed details |
| `api.update_external_feed` | public | write | documented | Update external feed |
| `mcp.branding_fetch_brand_from_website` | mcp | write | verified | Suggest a brand kit from a website |
| `mcp.branding_get_brand` | mcp | read | verified | Get the brand kit |
| `mcp.branding_get_social_icons` | mcp | read | verified | List custom social icons |
| `mcp.branding_update_brand` | mcp | write | documented | Update the brand kit |
| `mcp.branding_update_brand_website` | mcp | write | documented | Set the website of the brand kit |
| `mcp.branding_upsert_social_icon` | mcp | write | documented | Add or update a custom social icon |
| `mcp.email_editor_convert_html` | mcp | write | verified | Convert HTML into a drag-and-drop design |
| `mcp.email_editor_create_template` | mcp | write | verified | Create a drag-and-drop email template |
| `mcp.email_editor_update_template` | mcp | write | verified | Update a drag-and-drop email template |

## Transactional email and developer settings (123)

| id | surface | kind | status | name |
|---|---|---|---|---|
| `inferred.api_keys.create_api_key` | private | account_security | inferred | Create an API key |
| `inferred.api_keys.create_smtp_key` | private | account_security | inferred | Create an SMTP key |
| `inferred.api_keys.delete_api_key` | private | account_security | inferred | Delete an API key |
| `inferred.api_keys.delete_smtp_key` | private | account_security | inferred | Delete an SMTP key |
| `inferred.api_keys.get_api_key` | private | account_security | inferred | Get one API key |
| `inferred.api_keys.regenerate_smtp_credentials` | private | account_security | inferred | Regenerate SMTP credentials |
| `inferred.api_keys.update_api_key` | private | account_security | inferred | Activate, deactivate or update an API key |
| `inferred.api_keys.update_api_key_details` | private | account_security | inferred | Update one API key's details |
| `inferred.api_keys.update_smtp_key` | private | account_security | inferred | Activate or deactivate an SMTP key |
| `inferred.transactional.check_sender_dependencies` | private | read | replayed | Check which automations use a sender |
| `inferred.transactional.complete_setup_wizard` | private | write | inferred | Mark the transactional email setup wizard as completed |
| `inferred.transactional.delete_email_backlog` | private | destructive | inferred | Delete the transactional email backlog |
| `inferred.transactional.delete_email_tag` | private | destructive | inferred | Delete a transactional email tag |
| `inferred.transactional.delete_statistics_tag` | private | destructive | inferred | Delete a tag from transactional email statistics |
| `inferred.transactional.export_email_statistics_csv` | private | read | inferred | Export transactional email statistics to CSV |
| `inferred.transactional.get_recipient_details` | private | read | inferred | Look up a transactional email recipient |
| `inferred.transactional.get_recipient_message_history` | private | read | inferred | Get the transactional emails sent to a recipient |
| `inferred.transactional.get_transactional_email_sent_info` | private | read | inferred | Get details of a transactional email sent to a contact |
| `inferred.transactional.save_log_retention_settings` | private | write | inferred | Change the transactional email log retention rules |
| `inferred.transactional.update_log_anonymisation` | private | write | inferred | Turn anonymisation of transactional email logs on or off |
| `inferred.webhooks.create_inbound_webhook` | private | integration | inferred | Create or rename an inbound webhook |
| `inferred.webhooks.create_outbound_webhook` | private | integration | inferred | Create an outbound webhook |
| `inferred.webhooks.delete_inbound_webhook` | private | destructive | inferred | Delete an inbound webhook |
| `inferred.webhooks.delete_outbound_webhook` | private | destructive | inferred | Delete an outbound webhook |
| `inferred.webhooks.get_inbound_action_mapping` | private | read | inferred | Get the field mapping of an inbound webhook action |
| `inferred.webhooks.get_inbound_webhook` | private | read | inferred | Get an inbound webhook |
| `inferred.webhooks.get_inbound_webhook_logs` | private | read | inferred | Get inbound webhook access logs |
| `inferred.webhooks.get_inbound_webhook_test_events` | private | read | inferred | Get test events received by an inbound webhook |
| `inferred.webhooks.get_outbound_webhook` | private | read | inferred | Get an outbound webhook |
| `inferred.webhooks.list_contact_attributes_for_mapping` | private | read | inferred | List contact attributes available for webhook mapping |
| `inferred.webhooks.list_inbound_webhooks` | private | read | replayed | List inbound webhooks |
| `inferred.webhooks.save_inbound_webhook_mapping` | private | integration | inferred | Save the rules of an inbound webhook |
| `inferred.webhooks.send_outbound_webhook_test` | private | integration | inferred | Send a test request to a webhook URL |
| `inferred.webhooks.set_inbound_webhook_status` | private | integration | inferred | Enable or disable an inbound webhook |
| `inferred.webhooks.set_outbound_webhook_status` | private | integration | inferred | Enable or disable an outbound webhook |
| `inferred.webhooks.update_inbound_webhook_token` | private | account_security | inferred | Turn inbound webhook authentication on or off, or regenerate its token |
| `inferred.webhooks.update_outbound_webhook` | private | integration | inferred | Update an outbound webhook |
| `transactional_dev.block_contact` | private | write | verified | Block a contact from transactional emails |
| `transactional_dev.block_domain` | private | write | verified | Block a recipient domain for transactional emails |
| `transactional_dev.create_api_key` | private | account_security | inferred | Create an API key |
| `transactional_dev.create_outbound_webhook` | private | integration | inferred | Create an outbound webhook |
| `transactional_dev.create_smtp_key` | private | account_security | inferred | Create an SMTP key |
| `transactional_dev.delete_api_key` | private | account_security | inferred | Delete an API key |
| `transactional_dev.delete_email_log` | private | destructive | captured | Delete a transactional email log |
| `transactional_dev.delete_email_tag` | private | destructive | inferred | Delete a transactional email tag |
| `transactional_dev.delete_outbound_webhook` | private | destructive | inferred | Delete an outbound webhook |
| `transactional_dev.delete_smtp_key` | private | account_security | inferred | Delete an SMTP key |
| `transactional_dev.export_blocked_contacts_csv` | private | read | verified | Export blocked transactional contacts as CSV |
| `transactional_dev.export_email_logs_csv` | private | read | verified | Export transactional email logs as CSV |
| `transactional_dev.get_api_key_privileges_catalog` | private | read | verified | Get API key permission catalog |
| `transactional_dev.get_email_clicked_links` | private | read | verified | Get links clicked in a transactional email |
| `transactional_dev.get_email_event_history` | private | read | verified | Get a transactional email's event history |
| `transactional_dev.get_email_log_details` | private | read | verified | Get a transactional email's send details |
| `transactional_dev.get_email_log_filter_options` | private | read | verified | Get transactional log filter options |
| `transactional_dev.get_email_preview` | private | read | verified | Preview a sent transactional email |
| `transactional_dev.get_email_statistics` | private | read | verified | Get transactional email statistics |
| `transactional_dev.get_log_retention_settings` | private | read | verified | Get transactional log retention rules |
| `transactional_dev.get_outbound_webhook` | private | read | inferred | Get an outbound webhook |
| `transactional_dev.get_realtime_activity` | private | read | verified | Get recent transactional email activity |
| `transactional_dev.get_realtime_setup_status` | private | read | verified | Check whether transactional emails were ever sent |
| `transactional_dev.get_realtime_stats_by_minute` | private | read | verified | Get real-time transactional email stats per minute |
| `transactional_dev.get_realtime_stats_by_second` | private | read | verified | Get real-time transactional email stats per second |
| `transactional_dev.get_realtime_totals` | private | read | verified | Get real-time transactional email totals |
| `transactional_dev.get_smtp_relay_credentials` | private | read | verified | Get SMTP relay connection settings |
| `transactional_dev.get_step_up_auth_status` | private | read | verified | Check step-up authentication status |
| `transactional_dev.get_transactional_user_info` | private | read | verified | Get transactional app account context |
| `transactional_dev.get_webhook_event_sample_payload` | private | read | verified | Get a sample webhook payload for an event |
| `transactional_dev.get_webhooks_user_info` | private | read | verified | Get webhooks app account context |
| `transactional_dev.list_api_keys` | private | read | verified | List API keys |
| `transactional_dev.list_blocked_contacts` | private | read | verified | List blocked or unsubscribed transactional contacts |
| `transactional_dev.list_blocked_domains` | private | read | verified | List blocked transactional domains |
| `transactional_dev.list_email_tags` | private | read | verified | List transactional email tags |
| `transactional_dev.list_expiring_api_keys` | private | read | verified | List API keys expiring soon |
| `transactional_dev.list_inbound_webhooks` | private | read | inferred | List inbound webhooks |
| `transactional_dev.list_outbound_webhooks` | private | read | verified | List outbound webhooks |
| `transactional_dev.list_smtp_keys` | private | read | verified | List SMTP keys and SMTP settings |
| `transactional_dev.list_webhook_event_categories` | private | read | verified | List webhook event categories and events |
| `transactional_dev.regenerate_smtp_credentials` | private | account_security | inferred | Regenerate the SMTP login credentials |
| `transactional_dev.resend_email` | private | sends_messages | replayed | Resend a transactional email |
| `transactional_dev.save_log_retention_settings` | private | write | inferred | Change transactional log retention rules |
| `transactional_dev.search_email_logs` | private | read | verified | Search transactional email logs |
| `transactional_dev.send_webhook_test` | private | integration | inferred | Send a test webhook request |
| `transactional_dev.set_anonymous_tracking` | private | write | inferred | Turn anonymous transactional email tracking on or off |
| `transactional_dev.set_api_key_status` | private | account_security | inferred | Activate or deactivate an API key |
| `transactional_dev.set_outbound_webhook_status` | private | integration | inferred | Enable or disable an outbound webhook |
| `transactional_dev.set_smtp_key_status` | private | account_security | inferred | Enable or disable an SMTP key |
| `transactional_dev.unblock_contact` | private | write | verified | Unblock a transactional contact |
| `transactional_dev.unblock_domain` | private | write | verified | Unblock a transactional recipient domain |
| `transactional_dev.update_api_key_details` | private | account_security | inferred | Rename an API key or change its permissions |
| `transactional_dev.update_outbound_webhook` | private | integration | inferred | Edit an outbound webhook |
| `api.block_new_domain` | public | write | verified | Add a new domain to the list of blocked domains |
| `api.create_smtp_template` | public | write | verified | Create an email template |
| `api.create_webhook` | public | write | verified | Create a webhook |
| `api.delete_an_smtp_transactional_log` | public | destructive | documented | Delete an SMTP transactional log |
| `api.delete_blocked_domain` | public | destructive | verified | Unblock an existing domain from the list of blocked domains |
| `api.delete_hardbounces` | public | write | documented | Delete hardbounces |
| `api.delete_scheduled_email_by_id` | public | destructive | documented | Delete scheduled emails by batchId or messageId |
| `api.delete_smtp_template` | public | destructive | verified | Delete an inactive email template |
| `api.delete_webhook` | public | destructive | verified | Delete a webhook |
| `api.export_webhooks_history` | public | write | documented | Export webhook event history as CSV file |
| `api.get_aggregated_smtp_report` | public | read | verified | Get your transactional email activity aggregated over a period of time |
| `api.get_blocked_domains` | public | read | verified | Get the list of blocked domains |
| `api.get_email_event_report` | public | read | verified | Get all your transactional email activity (unaggregated events) |
| `api.get_inbound_email_attachment` | public | read | documented | Retrieve inbound attachment with download token. |
| `api.get_inbound_email_events` | public | read | verified | Get the list of all the events for the received emails. |
| `api.get_inbound_email_events_by_uuid` | public | read | documented | Fetch all events history for one particular received email. |
| `api.get_process` | public | read | verified | Get process details |
| `api.get_processes` | public | read | verified | Get background processes |
| `api.get_scheduled_email_by_id` | public | read | documented | Fetch scheduled emails by batchId or messageId |
| `api.get_smtp_report` | public | read | verified | Get your transactional email activity aggregated per day |
| `api.get_smtp_template` | public | read | verified | Returns the template information |
| `api.get_smtp_templates` | public | read | verified | Get the list of email templates |
| `api.get_transac_blocked_contacts` | public | read | verified | Get the list of blocked or unsubscribed transactional contacts |
| `api.get_transac_email_content` | public | read | verified | Get the personalized content of a sent transactional email |
| `api.get_transac_emails_list` | public | read | verified | Get the list of transactional emails on the basis of allowed filters |
| `api.get_webhook` | public | read | verified | Get a webhook details |
| `api.get_webhooks` | public | read | verified | Get all webhooks |
| `api.post_preview_smtp_email_templates` | public | write | verified | Generate the rendered preview of transactional template |
| `api.send_test_template` | public | sends_messages | documented | Send a template to your test list |
| `api.send_transac_email` | public | sends_messages | documented | Send a transactional email |
| `api.unblock_or_resubscribe_a_transactional_contact` | public | destructive | documented | Unblock or resubscribe a transactional contact |
| `api.update_smtp_template` | public | write | verified | Update an email template |
| `api.update_webhook` | public | write | verified | Update a webhook |
